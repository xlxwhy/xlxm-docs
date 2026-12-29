# -*- coding: utf-8 -*-
"""xlxm.cn 运营统一脚本（Google AdSense / Search Console）。

设计原则：所有运营操作都走本脚本的子命令，新增需求优先用 `api` 通用子命令，
不再为每个需求重复编写脚本。源码零密钥；凭证与快照默认读写私密目录
E:\\xfile\\xdata\\content\\xlxm（--dir 可覆盖）。

子命令：
  auth      一次性离线 OAuth，生成 credentials.json
  fetch     拉取 GSC + AdSense 运营数据快照（只读）
  sitemap   查看/提交 sitemap（带合规自查）
  inspect   批量核对 sitemap URL 的收录状态（URL Inspection API，只读）
  api       通用 Google API 调用，免写新脚本

示例：
  py bin/ops.py auth
  py bin/ops.py fetch --days 30
  py bin/ops.py sitemap --submit
  py bin/ops.py inspect --match /zh/finance/
  py bin/ops.py api GET /webmasters/v3/sites
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

DEFAULT_PRIVATE_DIR = r"E:\xfile\xdata\content\xlxm"
SNAPSHOT_SUBDIR = "snapshots"   # 数据快照统一存 <私密目录>/snapshots/
OPS_SUBDIR = "ops"              # 每日分析日志统一存 <私密目录>/ops/
DEFAULT_REPO = r"D:\ndev\temp\xlxm-docs"
TOKEN_URL = "https://oauth2.googleapis.com/token"
GSC_BASE = "https://www.googleapis.com/webmasters/v3"
ADSENSE_BASE = "https://adsense.googleapis.com/v2"

SITEMAPS = [
    "https://xlxm.cn/sitemap.xml",
]
# document/akshare 为第三方文档镜像，已整站 noindex：其 sitemap 既不提交，也不保留在 GSC
# （--delete 的判据即「除 SITEMAPS 外全部删除」，无需单独维护例外清单）
DISALLOWED_PATH_PARTS = ["/zh/news/", "/zh/article/", "/zh/document/"]
AUTH_SCOPES = [
    "https://www.googleapis.com/auth/adsense.readonly",
    "https://www.googleapis.com/auth/webmasters",
]
GSC_METRICS = ["clicks", "impressions", "ctr", "position"]
ADSENSE_METRICS = [
    "ESTIMATED_EARNINGS", "PAGE_VIEWS", "IMPRESSIONS", "CLICKS",
    "PAGE_VIEWS_CTR", "PAGE_VIEWS_RPM", "IMPRESSIONS_RPM",
]


# ---------------- 基础：凭证 / Token / HTTP ----------------
def load_credentials(private_dir):
    path = os.path.join(private_dir, "credentials.json")
    if not os.path.exists(path):
        raise SystemExit("未找到凭证：%s（先运行 py bin/ops.py auth）" % path)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def refresh_access_token(creds):
    data = urllib.parse.urlencode({
        "client_id": creds["client_id"],
        "client_secret": creds["client_secret"],
        "refresh_token": creds["refresh_token"],
        "grant_type": "refresh_token",
    }).encode("utf-8")
    req = urllib.request.Request(TOKEN_URL, data=data)
    with urllib.request.urlopen(req, timeout=30) as resp:
        tok = json.load(resp)
    if "access_token" not in tok:
        raise SystemExit("刷新 access_token 失败：%s" % tok)
    return tok["access_token"]


def api_request(method, url, token, body=None):
    """返回解析后的 JSON；空响应返回 None。出错时打印响应正文便于定位。"""
    headers = {"Authorization": "Bearer " + token}
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw.strip() else None
    except urllib.error.HTTPError as e:
        raise SystemExit("HTTP %s %s\n%s\n%s" % (
            e.code, url, e.read().decode("utf-8", errors="replace"), e.reason))


def snapshot_dir(private_dir):
    d = os.path.join(private_dir, SNAPSHOT_SUBDIR)
    os.makedirs(d, exist_ok=True)
    return d


def save_snapshot(private_dir, name, payload):
    path = os.path.join(snapshot_dir(private_dir), name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print("已写入：", path)
    return path


def pick_gsc_site(token, preferred=None):
    res = api_request("GET", GSC_BASE + "/sites", token) or {}
    sites = [s.get("siteUrl") for s in res.get("siteEntry", []) or res.get("site", [])]
    if preferred:
        if preferred not in sites:
            raise SystemExit("指定 siteUrl 不在已验证资源中：%s\n可选：%s" % (preferred, sites))
        return preferred
    # 精确匹配 xlxm.cn（排除 xlxf.cn、isemes.com 等其他资源）
    for exact in ("sc-domain:xlxm.cn", "https://xlxm.cn/", "http://xlxm.cn/"):
        if exact in sites:
            return exact
    candidates = [s for s in sites if "xlxm.cn" in s]
    if not candidates:
        raise SystemExit("未找到 xlxm.cn 的 GSC 已验证资源：%s" % sites)
    return candidates[0]


def pick_adsense_account(token, publisher_id=None):
    res = api_request("GET", ADSENSE_BASE + "/accounts", token) or {}
    accounts = [a["name"] for a in res.get("accounts", [])]
    if not accounts:
        raise SystemExit("AdSense API 未返回账号（确认已启用 AdSense Management API v2）")
    if publisher_id:
        for a in accounts:
            if publisher_id in a:
                return a
    return accounts[0]


# ---------------- 子命令 auth ----------------
class _AuthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        qs = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        code = qs.get("code", [None])[0]
        self.server.auth_code = code
        self.server.auth_error = qs.get("error", [None])[0]
        body = ("授权成功，可关闭此页面" if code else "授权失败：%s" % self.server.auth_error).encode("utf-8")
        self.send_response(200 if code else 400)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def cmd_auth(args):
    secret_file = os.path.join(args.dir, "client_secret.json")
    out_file = os.path.join(args.dir, "credentials.json")
    if not os.path.exists(secret_file):
        raise SystemExit("未找到 client_secret.json，请下载并放到：%s" % secret_file)
    with open(secret_file, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    cfg = cfg.get("installed", cfg)
    server = HTTPServer(("127.0.0.1", 0), _AuthHandler)
    redirect_uri = "http://127.0.0.1:%d/" % server.server_address[1]
    params = {
        "client_id": cfg["client_id"], "redirect_uri": redirect_uri,
        "response_type": "code", "scope": " ".join(AUTH_SCOPES),
        "access_type": "offline", "prompt": "consent", "include_granted_scopes": "true",
    }
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode(params)
    print("\n请在浏览器打开下列链接，用拥有者 Google 账号授权（若提示“未验证应用”点“高级→继续”）：\n")
    print(url, "\n")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    server.handle_request()
    code = getattr(server, "auth_code", None)
    server.server_close()
    if not code:
        raise SystemExit("未拿到授权码：%s" % getattr(server, "auth_error", None))
    data = urllib.parse.urlencode({
        "code": code, "client_id": cfg["client_id"], "client_secret": cfg["client_secret"],
        "redirect_uri": redirect_uri, "grant_type": "authorization_code",
    }).encode("utf-8")
    with urllib.request.urlopen(urllib.request.Request(TOKEN_URL, data=data), timeout=30) as resp:
        token = json.load(resp)
    refresh_token = token.get("refresh_token")
    if not refresh_token:
        raise SystemExit("未返回 refresh_token，请确认已选离线授权；必要时撤销第三方应用访问后重试")
    creds = {
        "client_id": cfg["client_id"], "client_secret": cfg["client_secret"],
        "refresh_token": refresh_token,
        "publisher_id": "ca-pub-6579111049316949", "site_url": "https://xlxm.cn/",
    }
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(creds, f, ensure_ascii=False, indent=2)
    print("授权成功，凭证已写入：", out_file)
    print("已授予 scope：", token.get("scope"))


# ---------------- 子命令 fetch ----------------
def fetch_gsc(token, site_url, start, end):
    url = "%s/sites/%s/searchAnalytics/query" % (GSC_BASE, urllib.parse.quote(site_url, safe=""))
    res = api_request("POST", url, token, {
        "startDate": start, "endDate": end,
        "dimensions": ["query", "page"], "type": "web", "rowLimit": 5000,
    }) or {}
    rows = []
    for r in res.get("rows", []):
        keys = r.get("keys", [])
        rows.append({
            "query": keys[0] if len(keys) > 0 else "",
            "page": keys[1] if len(keys) > 1 else "",
            "clicks": r.get("clicks", 0), "impressions": r.get("impressions", 0),
            "ctr": r.get("ctr", 0), "position": r.get("position", 0),
        })
    return {"site_url": site_url, "start": start, "end": end, "total_rows": len(rows), "rows": rows}


def fetch_adsense(token, account, start, end):
    s, e = dt.date.fromisoformat(start), dt.date.fromisoformat(end)
    params = [
        ("dateRange", "CUSTOM"),
        ("startDate.year", str(s.year)), ("startDate.month", str(s.month)), ("startDate.day", str(s.day)),
        ("endDate.year", str(e.year)), ("endDate.month", str(e.month)), ("endDate.day", str(e.day)),
        ("dimensions", "DATE"), ("dimensions", "PAGE_URL"), ("orderBy", "+DATE"), ("limit", "50000"),
    ]
    params += [("metrics", m) for m in ADSENSE_METRICS]
    url = "%s/%s/reports:generate?%s" % (ADSENSE_BASE, account, urllib.parse.urlencode(params))
    res = api_request("GET", url, token) or {}
    raw_headers = res.get("headers", [])
    headers = [h["name"] if isinstance(h, dict) else h for h in raw_headers]
    rows = [dict(zip(headers, r.get("cells", []))) for r in res.get("rows", [])]
    return {"account": account, "start": start, "end": end, "headers": headers,
            "total_matched_rows": res.get("totalMatchedRows"), "rows": rows}


def cmd_fetch(args):
    today = dt.date.today()
    end = args.end or (today - dt.timedelta(days=2)).isoformat()
    start = args.start or (today - dt.timedelta(days=args.days + 2)).isoformat()
    stamp = today.strftime("%Y%m%d")
    creds = load_credentials(args.dir)
    token = refresh_access_token(creds)
    if args.only in (None, "gsc"):
        site = pick_gsc_site(token, args.site_url)
        gsc = fetch_gsc(token, site, start, end)
        save_snapshot(args.dir, "gsc_%s.json" % stamp, gsc)
        print("GSC 行数：", gsc["total_rows"])
    if args.only in (None, "adsense"):
        account = pick_adsense_account(token, creds.get("publisher_id"))
        ads = fetch_adsense(token, account, start, end)
        save_snapshot(args.dir, "adsense_%s.json" % stamp, ads)
        print("AdSense 行数：", len(ads["rows"]))


# ---------------- 子命令 sitemap ----------------
def check_sitemap_content(repo_root, feedpath):
    rel = urllib.parse.urlparse(feedpath).path.lstrip("/")
    local = {"sitemap.xml": "docs/.vitepress/dist/sitemap.xml",
             "document/akshare/sitemap.xml": "docs/.vitepress/dist/document/akshare/sitemap.xml"}.get(rel)
    if not local:
        print("  [跳过本地内容检查] 未映射构建产物：", feedpath)
        return True
    path = os.path.join(repo_root, local)
    if not os.path.exists(path):
        print("  [警告] 本地构建产物不存在：%s（请确认线上已部署最新 sitemap）" % path)
        return True
    urls = re.findall(r"<loc>(.*?)</loc>", open(path, encoding="utf-8").read())
    bad = [u for u in urls if any(p in u for p in DISALLOWED_PATH_PARTS)]
    print("  本地检查：%s，共 %d 个 URL" % (local, len(urls)))
    if bad:
        print("  [合规阻断] 发现已下线历史内容 %d 条：\n    %s" % (len(bad), "\n    ".join(bad[:10])))
        return False
    return True


def cmd_sitemap(args):
    creds = load_credentials(args.dir)
    token = refresh_access_token(creds)
    site = pick_gsc_site(token, args.site_url)
    q = urllib.parse.quote(site, safe="")
    raw_sitemaps = (api_request("GET", "%s/sites/%s/sitemaps" % (GSC_BASE, q), token) or {}).get("sitemap", [])
    submitted = {(s.get("path") or s.get("feedPath")): s for s in raw_sitemaps}
    print("GSC 资源：%s" % site)
    print("当前已提交 sitemap：%s\n" % (list(submitted.keys()) or "无"))
    for feedpath in SITEMAPS:
        st = submitted.get(feedpath, {})
        indexed = st.get("contents", [{}])[0].get("indexed", "-") if st.get("contents") else "-"
        print("待处理：%s | 已提交=%s | 上次提交=%s | 上次抓取=%s | 已收录=%s" % (
            feedpath, bool(st), st.get("lastSubmitted", "-"), st.get("lastDownloaded", "-"), indexed))
        if not args.submit:
            continue
        if feedpath in submitted and not args.force:
            print("  [跳过] 已提交，如需刷新请加 --force")
            continue
        if not check_sitemap_content(args.repo, feedpath):
            raise SystemExit("合规自查未通过，已中止提交。请先清理 sitemap 中的历史内容。")
        target = "%s/sites/%s/sitemaps/%s" % (GSC_BASE, q, urllib.parse.quote(feedpath, safe=""))
        api_request("PUT", target, token)
        print("  已提交：", feedpath)
    if args.delete:
        stale = [p for p in submitted if p not in SITEMAPS]
        if not stale:
            print("\n没有需要删除的 sitemap（白名单外已无残留）")
        for feedpath in stale:
            target = "%s/sites/%s/sitemaps/%s" % (GSC_BASE, q, urllib.parse.quote(feedpath, safe=""))
            api_request("DELETE", target, token)
            print("  已删除：", feedpath)
    if not args.submit and not args.delete:
        print("\n（当前为查看模式；加 --submit 提交/刷新，加 --delete 清理白名单外的失效 sitemap）")
    if args.submit:
        print("\n合规提醒：提交前须确认 crypto 板块页面已设 hideAdContent:true 并已部署"
              "（2026-12-27 已补齐，见 ctx-compliance.md 第三节）。")


# ---------------- 子命令 api（通用调用，免写新脚本） ----------------
def resolve_api_url(path, base):
    if path.startswith("http://") or path.startswith("https://"):
        return path
    base_map = {"gsc": GSC_BASE, "adsense": ADSENSE_BASE}
    if base:
        return base_map[base] + path
    if path.startswith("/webmasters/v3"):
        return "https://www.googleapis.com" + path
    if path.startswith("/v2/"):
        return ADSENSE_BASE + path[3:]  # ADSENSE_BASE 已含 /v2
    if path.startswith("/sites"):
        return GSC_BASE + path
    raise SystemExit("无法从路径推断 API 基址，请显式指定 --base gsc|adsense 或传完整 URL")


def cmd_api(args):
    creds = load_credentials(args.dir)
    token = refresh_access_token(creds)
    body = None
    if args.body:
        raw = args.body
        if raw.startswith("@"):
            with open(raw[1:], "r", encoding="utf-8") as f:
                raw = f.read()
        body = json.loads(raw)
    url = resolve_api_url(args.path, args.base)
    res = api_request(args.method, url, token, body)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    if args.save:
        save_snapshot(args.dir, args.save, res)


# ---------------- 子命令 inspect（URL Inspection：核对收录状态） ----------------
INSPECT_API = "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect"


def local_sitemap_urls(repo_root):
    path = os.path.join(repo_root, "docs/.vitepress/dist/sitemap.xml")
    if not os.path.exists(path):
        raise SystemExit("未找到本地 sitemap：%s（请先本地构建 vitepress build docs）" % path)
    with open(path, "r", encoding="utf-8") as f:
        return re.findall(r"<loc>(.*?)</loc>", f.read())


def inspect_one(token, site_url, url):
    res = api_request("POST", INSPECT_API, token, {
        "inspectionUrl": url, "siteUrl": site_url, "languageCode": "zh-CN",
    }) or {}
    st = (res.get("inspectionResult") or {}).get("indexStatusResult") or {}
    return {
        "url": url,
        "verdict": st.get("verdict", "-"),
        "coverageState": st.get("coverageState", "-"),
        "indexingState": st.get("indexingState", "-"),
        "robotsTxtState": st.get("robotsTxtState", "-"),
        "pageFetchState": st.get("pageFetchState", "-"),
        "lastCrawlTime": st.get("lastCrawlTime", "-"),
        "googleCanonical": st.get("googleCanonical", "-"),
        "userCanonical": st.get("userCanonical", "-"),
    }


def cmd_inspect(args):
    creds = load_credentials(args.dir)
    token = refresh_access_token(creds)
    site = pick_gsc_site(token, args.site_url)
    urls = args.url or local_sitemap_urls(args.repo)
    if args.match:
        urls = [u for u in urls if re.search(args.match, u)]
    if args.max:
        urls = urls[:args.max]
    if not urls:
        raise SystemExit("没有待检查的 URL")
    print("GSC 资源：%s\n待检查 URL：%d 条\n" % (site, len(urls)))
    rows = [inspect_one(token, site, u) for u in urls]
    for r in rows:
        print("[%s] %s\n      覆盖=%s | 编制=%s | robots=%s | 抓取=%s | 上次抓取=%s" % (
            r["verdict"], r["url"], r["coverageState"], r["indexingState"],
            r["robotsTxtState"], r["pageFetchState"], r["lastCrawlTime"]))
    passed = sum(1 for r in rows if r["verdict"] == "PASS")
    print("\n汇总：已收录 %d / %d（收录率 %.0f%%）" % (passed, len(rows), passed * 100.0 / len(rows)))
    stamp = dt.date.today().strftime("%Y%m%d")
    save_snapshot(args.dir, "index_status_%s.json" % stamp, {"site_url": site, "rows": rows})


# ---------------- 子命令 note（按天生成运营分析日志骨架，纯本地） ----------------
def _latest_snapshot(private_dir, prefix):
    d = snapshot_dir(private_dir)
    # 只认「前缀 + 8 位日期」的快照，避免把 gsc_pages_YYYYMMDD.json 之类派生快照当成主快照
    pat = re.compile(r"^%s\d{8}\.json$" % re.escape(prefix))
    files = [f for f in os.listdir(d) if pat.match(f)]
    if not files:
        return None
    path = os.path.join(d, sorted(files)[-1])
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _gsc_stats(data):
    rows = data.get("rows", [])
    clicks = sum(r.get("clicks", 0) for r in rows)
    impressions = sum(r.get("impressions", 0) for r in rows)
    ctr = clicks / impressions * 100 if impressions else 0
    pos = sum(r.get("position", 0) * r.get("impressions", 0) for r in rows) / impressions if impressions else 0
    top_q = sorted(rows, key=lambda r: r.get("clicks", 0), reverse=True)[:10]
    top_p = {}
    for r in rows:
        p = r["page"]
        d = top_p.setdefault(p, {"clicks": 0, "impressions": 0})
        d["clicks"] += r.get("clicks", 0)
        d["impressions"] += r.get("impressions", 0)
    top_pages = sorted(top_p.items(), key=lambda x: x[1]["clicks"], reverse=True)[:10]
    return {"clicks": clicks, "impressions": impressions, "ctr": ctr, "position": pos,
            "top_queries": top_q, "top_pages": top_pages, "start": data.get("start"), "end": data.get("end")}


def _adsense_stats(data):
    headers = data.get("headers", [])
    rows = data.get("rows", [])
    # 兼容 dict 行与 cells 列表行
    dict_rows = [r if isinstance(r, dict) else dict(zip(headers, r)) for r in rows]
    def num(v):
        try:
            return float(str(v).replace(",", ""))
        except (TypeError, ValueError):
            return 0.0
    def col(name):
        return sum(num(r.get(name, 0)) for r in dict_rows)
    return {"earnings": col("ESTIMATED_EARNINGS"), "page_views": col("PAGE_VIEWS"),
            "impressions": col("IMPRESSIONS"), "clicks": col("CLICKS"),
            "start": data.get("start"), "end": data.get("end")}


def cmd_note(args):
    """从最新快照生成当天运营分析日志骨架（含核心指标自动填充），纯本地不联网。"""
    day = args.date or dt.date.today().isoformat()
    ops_dir = os.path.join(args.dir, OPS_SUBDIR)
    os.makedirs(ops_dir, exist_ok=True)
    note_path = os.path.join(ops_dir, "%s.md" % day)
    if os.path.exists(note_path) and not args.force:
        raise SystemExit("日志已存在：%s（加 --force 覆盖）" % note_path)

    gsc = _latest_snapshot(args.dir, "gsc_")
    ads = _adsense_stats(_latest_snapshot(args.dir, "adsense_")) if _latest_snapshot(args.dir, "adsense_") else None
    gs = _gsc_stats(gsc) if gsc else None
    period = (gs or ads or {}).get("end", "")
    start = (gs or ads or {}).get("start", "")

    lines = [
        "# 运营分析 · %s" % day, "",
        "> 私密运营知识库，不进公开仓库。模板见 `_template.md`，索引见 `index.md`。", "",
        "## 一、数据来源与口径",
        "- 分析日期：%s（数据延迟：GSC T-2~T-3、AdSense T-2）" % day,
        "- 数据区间：%s ~ %s" % (start or "?", period or "?"),
        "- 快照：`%s/` 下 %s" % (SNAPSHOT_SUBDIR, ", ".join(f for f in sorted(os.listdir(snapshot_dir(args.dir))) if f.startswith(("gsc_", "adsense_")) and f.endswith(".json")) or "无（先运行 py bin/ops.py fetch）"),
        "", "## 二、核心指标（自动填充）",
        "| 指标 | 本期 | 环比/上期 | 备注 |", "|------|------|-----------|------|",
    ]
    if gs:
        lines += [
            "| GSC 点击 / 展示 | %d / %d | | |" % (gs["clicks"], gs["impressions"]),
            "| GSC 平均 CTR / 加权排名 | %.2f%% / %.1f | | |" % (gs["ctr"], gs["position"]),
        ]
    if ads:
        lines += [
            "| AdSense 估算收益 | %.2f | | 币种以账号为准 |" % ads["earnings"],
            "| AdSense 展示 / 点击 / 页面浏览 | %.0f / %.0f / %.0f | | |" % (ads["impressions"], ads["clicks"], ads["page_views"]),
        ]
    if not gs and not ads:
        lines.append("| （无快照数据，请先 fetch） | | | |")
    lines += ["", "## 三、GSC 分析结论"]
    if gs:
        lines.append("- 高点击查询词 Top10：")
        for r in gs["top_queries"]:
            lines.append("  - `%s` 点击 %d / 展示 %d / 排名 %.1f" % (r["query"], r["clicks"], r["impressions"], r["position"]))
        lines.append("- 高点击落地页 Top10：")
        for p, d in gs["top_pages"]:
            lines.append("  - %s 点击 %d / 展示 %d" % (p, d["clicks"], d["impressions"]))
    lines += ["- 高曝光低点击词（优化标题/摘要机会）：",
              "- 有排名有价值的长尾词（可扩写专题）：",
              "- 新出现的查询词 / 内容缺口：", "",
              "## 四、AdSense 分析结论",
              "- 高收益页面 / 高 RPM 页面：",
              "- 收益波动与可能原因：", "",
              "## 五、内容改进行动项",
              "| # | 动作 | 对应页面/选题 | 优先级 | 状态 |",
              "|---|------|---------------|--------|------|",
              "| 1 | | | | 待办 |", "",
              "## 六、合规自查（对照 ctx-compliance.md）",
              "- [ ] 无荐股/预测涨跌/收益承诺/买卖点位（红线 1/2/7）",
              "- [ ] 原创科普、无采集洗稿 AI 灌水（红线 3）",
              "- [ ] 加密页 `hideAdContent:true`、合规页/支持页不投广告",
              "- [ ] 问题页保留免责声明、入口无死链",
              "- 结论：通过 / 需整改（说明）", "",
              "## 七、sitemap / 提交动作",
              "- 本次是否提交/刷新 sitemap：否 / 是（`py bin/ops.py sitemap --submit`）",
              "- 合规自查与结果：", ""]

    with open(note_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("已生成日志骨架：", note_path)
    # 追加索引行
    idx = os.path.join(ops_dir, "index.md")
    if os.path.exists(idx):
        with open(idx, "r", encoding="utf-8") as f:
            txt = f.read()
        row = "| %s | %s ~ %s | `py bin/ops.py fetch` | （待填） | | |\n" % (day, start or "?", period or "?")
        if row.strip() not in txt:
            txt = txt.rstrip() + "\n" + row
            with open(idx, "w", encoding="utf-8") as f:
                f.write(txt)
            print("已更新索引：", idx)


# ---------------- CLI ----------------
def build_parser():
    p = argparse.ArgumentParser(description="xlxm.cn 运营统一脚本")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add_common(sp):
        sp.add_argument("--dir", default=DEFAULT_PRIVATE_DIR, help="私密目录")

    sp = sub.add_parser("auth", help="一次性离线 OAuth 生成 credentials.json")
    add_common(sp)
    sp.set_defaults(func=cmd_auth)

    sp = sub.add_parser("fetch", help="拉取 GSC + AdSense 运营数据快照")
    add_common(sp)
    sp.add_argument("--days", type=int, default=30)
    sp.add_argument("--start")
    sp.add_argument("--end")
    sp.add_argument("--only", choices=["gsc", "adsense"])
    sp.add_argument("--site-url")
    sp.set_defaults(func=cmd_fetch)

    sp = sub.add_parser("sitemap", help="查看/提交/删除 sitemap（带合规自查）")
    add_common(sp)
    sp.add_argument("--submit", action="store_true")
    sp.add_argument("--force", action="store_true")
    sp.add_argument("--delete", action="store_true", help="删除已提交但不在 SITEMAPS 内（即主站之外）的 sitemap")
    sp.add_argument("--site-url")
    sp.add_argument("--repo", default=DEFAULT_REPO)
    sp.set_defaults(func=cmd_sitemap)

    sp = sub.add_parser("api", help="通用 Google API 调用")
    add_common(sp)
    sp.add_argument("method", help="GET/POST/PUT/DELETE")
    sp.add_argument("path", help="完整 URL 或相对路径（如 /webmasters/v3/sites）")
    sp.add_argument("--body", help="JSON 字符串或 @文件路径")
    sp.add_argument("--base", choices=["gsc", "adsense"], help="显式指定 API 基址")
    sp.add_argument("--save", help="将响应存为私密目录下的文件名")
    sp.set_defaults(func=cmd_api)

    sp = sub.add_parser("inspect", help="批量核对 sitemap URL 收录状态（URL Inspection API）")
    add_common(sp)
    sp.add_argument("--url", action="append", help="只检查指定 URL，可重复传入")
    sp.add_argument("--match", help="用正则筛选本地 sitemap 中的 URL，如 /zh/finance/")
    sp.add_argument("--max", type=int, default=0, help="最多检查条数（0 表示不限）")
    sp.add_argument("--site-url")
    sp.add_argument("--repo", default=DEFAULT_REPO)
    sp.set_defaults(func=cmd_inspect)

    sp = sub.add_parser("note", help="从最新快照生成当天运营分析日志骨架（纯本地）")
    add_common(sp)
    sp.add_argument("--date", help="日志日期 YYYY-MM-DD（默认今天）")
    sp.add_argument("--force", action="store_true", help="覆盖已存在的日志")
    sp.set_defaults(func=cmd_note)
    return p


def main():
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

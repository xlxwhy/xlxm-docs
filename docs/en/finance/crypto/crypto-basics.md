---
layout: doc
hideAdContent: true
title: Blockchain & Wallet Safety
description: Distributed ledger principles, public/private keys, seed phrases, wallet types and security risks. Technical education only, not investment advice.
keywords: blockchain, distributed ledger, consensus, private key, seed phrase, wallet safety
date: 2026-12-27
---

# Blockchain & Wallet Safety

> This article is technical and safety education only, **not about any specific token, trading or investment advice**. Comply with local laws.

## What Is a Blockchain

A blockchain is a distributed ledger maintained by multiple parties: transactions are grouped into blocks linked chronologically, with cryptographic hashes and consensus mechanisms making data hard to alter.

- **Distributed ledger**: copies held by multiple nodes, reducing single-point failure.
- **Consensus**: how nodes agree on ledger state, e.g. Proof of Work (PoW), Proof of Stake (PoS), each trading off security, energy and decentralization.
- **Immutability**: altering past blocks requires recomputing subsequent hashes and controlling sufficient nodes (costly, not absolute).

## Public Keys, Private Keys & Addresses

- **Private key**: secret random data that controls assets; **lost = unrecoverable, leaked = assets lost**.
- **Public key / address**: derived one-way from the private key, safe to share for receiving.
- **Seed phrase (mnemonic)**: human-readable backup (often 12/24 words), equivalent to the private key; store offline.

## Wallet Types & Safety

| Type | Description | Security profile |
|------|-------------|------------------|
| Custodial | Keys held by a platform | Convenient, depends on platform security |
| Self-custody software | Keys on local device | User responsible for backup and device safety |
| Hardware | Keys on dedicated offline device | Reduces online attack surface; physical loss/firmware risk |

Common risks: phishing sites and fake apps, fake airdrops and approval traps, screenshots/uploads of keys, smart-contract bugs, keyloggers. **Anyone asking for your seed phrase or private key is a scam.**

## Compliance

Virtual currency trading, token issuance and related financial services are restricted or prohibited in many jurisdictions. Understanding the technology does not mean participating; beware of "guaranteed high return" scams.

> **Risk Notice**: Technical education only, **not investment advice or trading guidance**. See [Disclaimer](/en/site/disclaimer).

Further reading: [Crypto Overview](/en/finance/crypto/) · [Disclaimer](/en/site/disclaimer)

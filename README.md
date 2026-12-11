# AI Negotiation Platform

An autonomous multi-agent negotiation and settlement platform designed for B2B scenarios, with private mandates, database-enforced constraints, and auditable decisions.

## Project overview

The platform design brings together three specialized agents:

- **Buyer Agent:** negotiates within the buyer's private budget and purchasing constraints.
- **Seller Agent:** negotiates within the seller's private minimum price and selling conditions.
- **Neutral Arbiter:** helps resolve negotiation deadlocks through structured arbitration and possible human escalation.

The central design principle is that an LLM should propose actions, not authorize binding business decisions. PostgreSQL is intended to enforce mandates, validate actions, and control settlement transitions.

## Key capabilities documented

- Independent Buyer and Seller negotiation agents
- Session-specific private negotiation mandates
- Database-level mandate validation
- Transaction-safe settlement design
- Neutral arbitration and human escalation
- Idempotency and duplicate-action protection
- Auditable negotiation decisions

## Architecture and technology

The documented architecture uses:

- **Orchestration:** n8n
- **Runtime LLM in the historical test environment:** Groq `openai/gpt-oss-120b`
- **Database in the historical test environment:** Supabase PostgreSQL 17
- **Enforcement design:** PostgreSQL functions and transaction controls

See the [Architecture Specification](AI_Negotiation_Platform_Architecture.md) and [Architecture Diagram](AI_Negotiation_Platform_Architecture.jpg).

## Historical validation evidence

The benchmark summary records historical user-executed results:

- 121 deterministic checks passed, 0 failed
- 15 of 15 documented benchmark scenarios passed
- 0 mandate violations in the reported benchmark results
- A separate concurrency test recorded 10 passes and 0 failures

These are historical results, not tests executed by this repository upgrade. Their scope and limitations are documented in the [Benchmark Summary](AI_Negotiation_Platform_Benchmark_Summary.md) and [Demo Data Notes](AI_Negotiation_Platform_Demo_Data.md).

## Repository scope and limitations

This repository is a documentation and presentation record of the project. It does **not** currently include the executable implementation artifacts needed to reproduce or deploy the complete system, such as:

- SQL migrations, database functions, or schema files
- n8n workflow JSON exports
- Executable benchmark runner scripts or the original SQL test files

Consequently, the historical benchmark results cannot be independently rerun from this repository alone. The documented results do not establish production readiness or guarantee every live LLM negotiation outcome. See the benchmark summary for known limitations.

## Project demo

Project demo on YouTube: https://youtu.be/CJDLmhsynDA

The approximately 4.5-minute demonstration presents the multi-agent negotiation workflow, database-enforced guardrails, and settlement process.

## Presentation

[View the project carousel (PDF)](Khalid_Negotiation_Platform_Carousel.pdf)

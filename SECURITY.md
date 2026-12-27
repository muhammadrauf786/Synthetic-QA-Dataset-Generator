# Security Policy

Supported version: v0.1.0, the initial public release.

This tool makes no network calls and needs no API key as published. The main risk is data quality, not intrusion: mock pairs must never be reported as real evaluation results. If you wire in a real LLM, keep keys in environment variables, never commit them, treat document chunks as untrusted input, and review generated pairs before using them to score a production system. Report security concerns privately through https://muhammadrauf.com/ai-solutions/ with a minimal reproduction, and never paste a real API key or private document text.

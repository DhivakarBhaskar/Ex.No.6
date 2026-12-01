# Python REST API Guide

Start from repository root: `python python/api_server.py`

The server listens on 127.0.0.1:8000.

- Method: POST
- Path: /analyze
- Content-Type: application/json

Request:
```json
{"force_n":30000,"area_mm2":200,"allowable_stress_mpa":150}
```

Success response (HTTP 200):
```json
{"stress_mpa":150.0,"factor_of_safety":1.0,"decision":"REVIEW","minimum_factor_of_safety":1.5}
```

Test:
```bash
curl -i -X POST http://127.0.0.1:8000/analyze -H "Content-Type: application/json" -d '{"force_n":30000,"area_mm2":200,"allowable_stress_mpa":150}'
```

HTTP status: 200 valid request; 400 malformed JSON, wrong shape, missing/extra fields, invalid values, empty/oversized body; 404 unknown endpoint.

This is a localhost classroom demo, not a production-ready public API. It has no authentication, TLS, rate limiting, or deployment hardening.

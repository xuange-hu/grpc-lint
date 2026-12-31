# grpc-lint

Audit **gRPC service configs** for the security issues that matter once
gRPC is your RPC layer: missing TLS (plaintext credentials on the wire),
missing auth metadata (no per-call authentication), reflection enabled
in production (service schema disclosure), and missing max message size
limits (memory exhaustion DoS).

## Install

```bash
pip install grpc-lint
```

## Quick start (中文)

```bash
# 审计一个 gRPC 服务配置
grpc-lint scan services/payment.proto

# 列出规则
grpc-lint rules
```

退出码：0 干净 · 1 有发现 · 2 解析错误。

## Usage (English)

```bash
# audit one gRPC service config
grpc-lint scan services/payment.proto

# list the rule set
grpc-lint rules
```

Exit codes: 0 clean · 1 findings · 2 parse error.

## Rules

| ID | Severity | What it catches |
|----|----------|-----------------|
| GR001 | critical | No TLS configured (plaintext credentials on the wire) |
| GR002 | high | No auth metadata configured (no per-call authentication) |
| GR003 | high | Reflection enabled in production (service schema disclosure) |
| GR004 | medium | No max message size limit configured (memory DoS) |
| GR005 | medium | No keepalive ping configured (zombie connections) |

## Test

```bash
python -m pytest -q
```

## Known limits

- Audits the *config/proto text*, not the running server.
- Auth detection is metadata-name based; custom auth schemes need a
  mapping file (planned).

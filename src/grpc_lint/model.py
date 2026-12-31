"""gRPC config model: parse .proto and YAML/JSON server configs."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path


class ConfigError(ValueError):
    """Raised when a gRPC config cannot be parsed."""


@dataclass
class GrpcConfig:
    path: str = ""
    has_tls: bool = False
    has_auth: bool = False
    has_reflection: bool = True
    has_max_message_size: bool = False
    has_keepalive: bool = False


def load(path: str | Path) -> GrpcConfig:
    p = Path(path)
    if not p.exists():
        raise ConfigError(f"no such file: {p}")
    try:
        text = p.read_text(encoding="utf-8-sig")
    except OSError as exc:
        raise ConfigError(f"unreadable: {exc}") from exc
    cfg = GrpcConfig()
    cfg.has_tls = bool(re.search(r"(ssl|tls|credentials|insecure\s*:\s*false)", text, re.I))
    cfg.has_auth = bool(re.search(r"(authorization|auth_metadata|interceptor|metadata)", text, re.I))
    cfg.has_reflection = not bool(re.search(r"reflection\s*:\s*false", text, re.I))
    cfg.has_max_message_size = bool(re.search(r"(max_receive|max_send|max_message|MaxSendMsgSize|MaxRecvMsgSize)", text, re.I))
    cfg.has_keepalive = bool(re.search(r"(keepalive|keep_alive|ping)", text, re.I))
    cfg.path = str(p)
    return cfg

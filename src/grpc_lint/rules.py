"""Rules: GR001 no TLS, GR002 no auth, GR003 reflection in prod,
GR004 no max message size, GR005 no keepalive."""
from __future__ import annotations

from dataclasses import dataclass

from .model import GrpcConfig


@dataclass
class Issue:
    rule: str
    severity: str
    message: str
    fix: str
    where: str = ""


def check_config(cfg: GrpcConfig) -> list[Issue]:
    out: list[Issue] = []

    if not cfg.has_tls:
        out.append(Issue(
            "GR001", "critical",
            "no TLS configured (plaintext credentials on the wire)",
            "enable TLS on the gRPC server",
            cfg.path,
        ))

    if not cfg.has_auth:
        out.append(Issue(
            "GR002", "high",
            "no auth metadata configured (no per-call authentication)",
            "add auth interceptor or metadata-based authentication",
            cfg.path,
        ))

    if cfg.has_reflection:
        out.append(Issue(
            "GR003", "high",
            "reflection enabled in production (service schema disclosure)",
            "disable reflection in production or gate behind auth",
            cfg.path,
        ))

    if not cfg.has_max_message_size:
        out.append(Issue(
            "GR004", "medium",
            "no max message size limit configured (memory DoS)",
            "set max receive/send message size limits",
            cfg.path,
        ))

    if not cfg.has_keepalive:
        out.append(Issue(
            "GR005", "medium",
            "no keepalive ping configured (zombie connections)",
            "enable keepalive ping to detect dead connections",
            cfg.path,
        ))

    return out


RULES = [
    ("GR001", "critical", "no TLS configured (plaintext on the wire)"),
    ("GR002", "high", "no auth metadata configured"),
    ("GR003", "high", "reflection enabled in production"),
    ("GR004", "medium", "no max message size limit"),
    ("GR005", "medium", "no keepalive ping configured"),
]

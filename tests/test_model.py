import pytest

from grpc_lint.model import ConfigError, GrpcConfig, load


def _write(tmp_path, name, text):
    p = tmp_path / name
    p.write_text(text, encoding="utf-8")
    return p


def test_load_proto(tmp_path):
    p = _write(tmp_path, "service.proto", (
        'syntax = "proto3";\n'
        'service PaymentService {\n'
        '  rpc Charge(ChargeRequest) returns (ChargeResponse);\n'
        '}\n'
    ))
    cfg = load(p)
    assert isinstance(cfg, GrpcConfig)
    assert cfg.has_tls is False


def test_missing_file(tmp_path):
    with pytest.raises(ConfigError):
        load(tmp_path / "gone.proto")

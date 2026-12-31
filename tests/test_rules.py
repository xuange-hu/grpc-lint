from grpc_lint.model import GrpcConfig
from grpc_lint.rules import RULES, check_config


def _cfg(**kw):
    base = dict(path="t.proto")
    base.update(kw)
    return GrpcConfig(**base)


def test_clean_config_is_silent():
    cfg = _cfg(has_tls=True, has_auth=True, has_reflection=False,
               has_max_message_size=True, has_keepalive=True)
    assert check_config(cfg) == []


def test_gr001_no_tls():
    assert any(i.rule == "GR001" for i in check_config(_cfg()))


def test_gr002_no_auth():
    assert any(i.rule == "GR002" for i in check_config(_cfg(has_auth=False)))


def test_gr003_reflection():
    assert any(i.rule == "GR003" for i in check_config(_cfg(has_reflection=True)))


def test_gr004_no_max_size():
    assert any(i.rule == "GR004" for i in check_config(_cfg(has_max_message_size=False)))


def test_gr005_no_keepalive():
    assert any(i.rule == "GR005" for i in check_config(_cfg(has_keepalive=False)))


def test_rules_table_complete():
    ids = {r[0] for r in RULES}
    assert {"GR001", "GR002", "GR003", "GR004", "GR005"} == ids

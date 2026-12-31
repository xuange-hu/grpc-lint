from grpc_lint.cli import main


def _write(tmp_path, name, text):
    p = tmp_path / name
    p.write_text(text, encoding="utf-8")
    return p


VULN_PROTO = (
    'syntax = "proto3";\n'
    'service PaymentService {\n'
    '  rpc Charge(ChargeRequest) returns (ChargeResponse);\n'
    '}\n'
)


def test_scan_reports_and_exit_code(tmp_path, capsys):
    p = _write(tmp_path, "service.proto", VULN_PROTO)
    assert main(["scan", str(p)]) == 1
    out = capsys.readouterr().out
    assert "GR001" in out and "GR002" in out


def test_scan_clean_exit_zero(tmp_path, capsys):
    p = _write(tmp_path, "service.proto", (
        'syntax = "proto3";\n'
        'service PaymentService {\n'
        '  rpc Charge(ChargeRequest) returns (ChargeResponse);\n'
        '}\n'
        '// tls: enabled\n'
        '// auth: interceptor\n'
        '// reflection: false\n'
        '// max_message_size: 4MB\n'
        '// keepalive: enabled\n'
    ))
    assert main(["scan", str(p)]) == 0
    assert "no findings" in capsys.readouterr().out


def test_missing_file_exit_two(tmp_path, capsys):
    assert main(["scan", str(tmp_path / "gone.proto")]) == 2
    assert "no such file" in capsys.readouterr().err


def test_rules_subcommand(tmp_path, capsys):
    assert main(["rules"]) == 0
    out = capsys.readouterr().out
    assert "GR001" in out and "GR005" in out


def test_no_command_is_usage_error(capsys):
    import pytest

    with pytest.raises(SystemExit):
        main([])

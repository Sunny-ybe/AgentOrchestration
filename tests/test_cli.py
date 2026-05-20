import pytest

from src.cli.main import cli


def test_deploy_fails_when_manifest_is_missing(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["ao", "deploy", "missing.yaml"])

    with pytest.raises(SystemExit) as exc_info:
        cli()

    assert exc_info.value.code == 2
    captured = capsys.readouterr()
    assert "manifest file not found: missing.yaml" in captured.err
    assert "Deploying agent" not in captured.out


def test_deploy_accepts_existing_manifest(monkeypatch, tmp_path, capsys):
    manifest = tmp_path / "agent.yaml"
    manifest.write_text("name: test-agent\n")
    monkeypatch.setattr("sys.argv", ["ao", "deploy", str(manifest)])

    cli()

    captured = capsys.readouterr()
    assert f"Deploying agent from manifest: {manifest}" in captured.out

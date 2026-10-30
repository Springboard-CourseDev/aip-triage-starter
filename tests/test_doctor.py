from pathlib import Path

from triage import doctor


def test_old_python_fails() -> None:
    assert not doctor.check_python((3, 11)).ok
    assert doctor.check_python((3, 12)).ok


def test_packages_are_installed() -> None:
    assert doctor.check_packages().ok


def test_data_files_present_in_repo() -> None:
    check = doctor.check_data_files()
    assert check.ok
    assert "recent 20" in check.detail


def test_missing_and_broken_data_files(tmp_path: Path) -> None:
    (tmp_path / "archive_issues.json").write_text("[]", encoding="utf-8")
    (tmp_path / "recent_issues.json").write_text("[{", encoding="utf-8")
    check = doctor.check_data_files(tmp_path)
    assert not check.ok
    assert "open_issues.json not found" in check.detail
    assert "recent_issues.json is not valid JSON" in check.detail


def test_variables_report_set_without_values() -> None:
    names = (*doctor.KEY_VARIABLES, doctor.MODEL_VARIABLE)
    env = {name: f"dummy-value-{i}" for i, name in enumerate(names)}
    check = doctor.check_api_keys(env)
    for name in names:
        assert f"{name} set" in check.detail
    for value in env.values():
        assert value not in check.detail
    assert not check.required


def test_variables_report_not_set() -> None:
    check = doctor.check_api_keys({})
    assert "ANTHROPIC_API_KEY not set" in check.detail
    assert "TRIAGE_MODEL not set" in check.detail


def test_env_file(tmp_path: Path) -> None:
    assert not doctor.check_env_file(tmp_path).ok
    (tmp_path / ".env").write_text("X=1\n", encoding="utf-8")
    assert doctor.check_env_file(tmp_path).ok


def test_info_checks_do_not_fail_the_run() -> None:
    checks = [
        doctor.Check("a", True, ""),
        doctor.Check("b", False, "", required=False),
    ]
    assert doctor.all_required_ok(checks)
    assert "[info] b" in doctor.format_checks(checks)


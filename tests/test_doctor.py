from pathlib import Path

from triage import doctor


def test_old_python_fails() -> None:
    assert not doctor.check_python((3, 11)).ok
    assert doctor.check_python((3, 12)).ok


def test_packages_are_installed() -> None:
    assert doctor.check_packages().ok


def test_data_files_present_in_repo() -> None:
    assert doctor.check_data_files().ok


def test_missing_and_broken_data_files(tmp_path: Path) -> None:
    (tmp_path / "closed_issues.json").write_text("[{", encoding="utf-8")
    check = doctor.check_data_files(tmp_path)
    assert not check.ok
    assert "open_issues.json not found" in check.detail
    assert "closed_issues.json is not valid JSON" in check.detail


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


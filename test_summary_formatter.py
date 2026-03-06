from summary_formatter import format_check_summary


def test_empty_checks():

    result = format_check_summary([])

    assert result == "Проверки: 0"


def test_all_ok():

    checks = [
        {"name": "SSL", "ok": True},
        {"name": "DNS", "ok": True},
    ]

    result = format_check_summary(checks)

    assert "✅ SSL — ок" in result


def test_errors():

    checks = [
        {"name": "DNS", "ok": False, "message": "таймаут"}
    ]

    result = format_check_summary(checks)

    assert "❌ DNS — таймаут" in result
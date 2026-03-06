def format_check_summary(checks: list[dict], lang: str = "ru") -> str:

    if lang == "en":
        header = f"Checks: {len(checks)}"
        ok_text = "ok"
    else:
        header = f"Проверки: {len(checks)}"
        ok_text = "ок"

    lines = [header]

    for item in checks:

        name = item.get("name", "?")
        ok = item.get("ok", False)
        message = item.get("message")

        icon = "✅" if ok else "❌"

        if message:
            line = f"{icon} {name} — {message}"
        else:
            line = f"{icon} {name} — {ok_text}"

        lines.append(line)

    return "\n".join(lines)
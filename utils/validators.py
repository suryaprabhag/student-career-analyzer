def validate_required_fields(**fields: str) -> None:
    missing = [label for label, value in fields.items() if not value.strip()]

    if missing:
        raise ValueError(f"Please enter: {', '.join(missing)}.")
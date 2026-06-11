"""Model routing: the single biggest cost lever in production AI.
Always pin exact model versions - aliases change behavior without notice."""
SECURITY_KEYWORDS = ("auth", "security", "crypto", "password", "token")


def route_to_model(file_path: str, lines_changed: int) -> str:
    sensitive = any(kw in file_path.lower() for kw in SECURITY_KEYWORDS)
    if sensitive or lines_changed > 200:
        return "gpt-4o-2024-11-20"          # complex/security-sensitive: frontier model
    return "gpt-4o-mini-2024-07-18"         # standard hunks: fast and cheap

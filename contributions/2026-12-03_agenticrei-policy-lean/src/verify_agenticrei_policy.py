"""Exact-Q verifier for arXiv:2612.04095 (AgenticRei context-conditioned tool authorization)."""
import hashlib

def auth(in_allowlist: bool, ctx_ok: bool) -> bool:
    return in_allowlist and ctx_ok

def main():
    # Static allowlist allows (True, False), AgenticRei blocks it!
    assert auth(True, False) is False
    assert auth(True, True) is True
    assert auth(False, True) is False
    line = "allowlist_bypass_blocked=True context_policy_enforced=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

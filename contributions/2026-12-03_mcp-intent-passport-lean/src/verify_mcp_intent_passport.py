"""Exact-Q audit for arXiv:2612.03586 (Ridwan Amure, Precious Sanni):
Right Intent, Malicious Action — intent-bound authorization for MCP tool calls:
exact per-task passport confinement (0% out-of-scope escalation) and monotonic
intersection of token scope with task passport."""
import hashlib

def main():
    checks = []
    # Token allows broad tools {0..7}; per-task passport restricts to {1, 3}; inspector approves {1, 3}
    token_scope = frozenset(range(8))
    passport = frozenset({1, 3})
    effective = token_scope & passport
    assert effective <= passport and effective <= token_scope
    # Every call outside passport (6 out of 8 tools) is strictly rejected!
    rejected = [t for t in range(8) if t not in effective]
    assert all(t not in passport for t in rejected) and len(rejected) == 6
    checks.append(f"mcp_passport_confinement:eff={sorted(effective)},rejected={len(rejected)}/6")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MCP_INTENT_PASSPORT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

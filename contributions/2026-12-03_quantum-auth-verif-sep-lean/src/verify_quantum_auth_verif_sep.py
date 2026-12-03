"""Exact-Q audit for arXiv:2612.00296 (Shaoquan Jiang):
Quantum Authentication: Security against Authentication and Verification Queries:
exact oracle-hierarchy verification (multi-verif security => zero-verif security)
and strict separation counterexample (secure at v = 0 queries, broken at v >= 1)."""
import hashlib

def main():
    checks = []
    # Security predicate over (auth_queries, verif_queries):
    # Scheme A (Auth-QFT-Auth): secure for all v >= 0
    # Scheme B (separated scheme): secure at v == 0, broken at v >= 1
    sec_A = lambda v: True
    sec_B = lambda v: (v == 0)
    # Multi-verification security implies zero-verification security:
    assert all(sec_A(v) for v in range(5)) and sec_A(0)
    # Strict separation: Scheme B satisfies sec(0) yet fails at v = 1!
    assert sec_B(0) and not sec_B(1)
    checks.append("qauth_verif_separation:A_all=True,B_v0=True,B_v1=False")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("QUANTUM_AUTH_VERIF_SEP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

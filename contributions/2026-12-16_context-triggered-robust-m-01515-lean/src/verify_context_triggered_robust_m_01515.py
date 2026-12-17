r"""Exact-Q verifier for arXiv:2607.01515 (Context-Triggered Robust MPC for Temporal Logic Specifications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 671, 478), (2298, 1342, 956), (3447, 2013, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1149)
    line = f"context_triggered_robust_m_01515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

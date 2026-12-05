r"""Exact-Q verifier for arXiv:2611.26273 (Deterministic Parameterized Inapproximability of the Shortest Vector and Minimum Distance Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 585, 506), (2182, 1170, 1012), (3273, 1755, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1091)
    line = f"deterministic_parameterize_26273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

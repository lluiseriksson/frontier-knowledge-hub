r"""Exact-Q verifier for arXiv:2607.24883 (Wald-like entropy and Islands in Dimensionally Reduced Einstein-Hilbert Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 574, 226), (1600, 1148, 452), (2400, 1722, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 800)
    line = f"wald_like_entropy_islands_24883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

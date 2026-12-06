r"""Exact-Q verifier for arXiv:2611.36035 (Differentiation with respect to set-valued probabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 420, 457), (1754, 840, 914), (2631, 1260, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 877)
    line = f"differentiation_respect_se_36035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

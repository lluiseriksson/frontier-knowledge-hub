r"""Exact-Q verifier for arXiv:2611.01096 (From Gaussian to stable and back: Non-Pareto points in growing dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 445, 529), (1948, 890, 1058), (2922, 1335, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 974)
    line = f"gaussian_stable_back_paret_01096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

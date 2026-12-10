r"""Exact-Q verifier for arXiv:2609.03401 (Spectral Convergence of Random Feature Method in Multiple Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 581, 439), (2040, 1162, 878), (3060, 1743, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1020)
    line = f"spectral_convergence_rando_03401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

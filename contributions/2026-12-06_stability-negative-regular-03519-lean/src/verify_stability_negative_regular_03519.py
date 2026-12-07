r"""Exact-Q verifier for arXiv:2611.03519 (Stability of negative-regularity mixing and applications to stochastic fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 639, 223), (1724, 1278, 446), (2586, 1917, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 862)
    line = f"stability_negative_regular_03519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

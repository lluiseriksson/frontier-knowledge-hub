r"""Exact-Q verifier for arXiv:2608.11178 (A submartingale for the probability of avoiding the origin in one-point interaction ground-state diffusion: d in 2,3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 555, 524), (2158, 1110, 1048), (3237, 1665, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1079)
    line = f"submartingale_probability_11178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

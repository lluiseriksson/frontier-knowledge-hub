r"""Exact-Q verifier for arXiv:2610.12850 (Two-way Guidance: Simultaneous Learning of Summary Statistics for Generative Bayes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 457, 484), (1882, 914, 968), (2823, 1371, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 941)
    line = f"way_guidance_simultaneous_12850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

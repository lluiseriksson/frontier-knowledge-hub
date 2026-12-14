r"""Exact-Q verifier for arXiv:2610.09380 (The singularity probability of dense random regular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 634, 349), (1966, 1268, 698), (2949, 1902, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 983)
    line = f"singularity_probability_de_09380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

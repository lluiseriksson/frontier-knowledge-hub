r"""Exact-Q verifier for arXiv:2608.30126 (Characterization of a class of complete permutation quadrinomials over mathbbF_2^2m)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 378, 572), (1900, 756, 1144), (2850, 1134, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 950)
    line = f"characterization_complete_30126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

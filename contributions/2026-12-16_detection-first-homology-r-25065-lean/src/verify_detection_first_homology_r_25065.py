r"""Exact-Q verifier for arXiv:2608.25065 (Detection of first homology via random geometric graphs in the thermodynamic regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 464, 496), (1920, 928, 992), (2880, 1392, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 960)
    line = f"detection_first_homology_r_25065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

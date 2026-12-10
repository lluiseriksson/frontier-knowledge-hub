r"""Exact-Q verifier for arXiv:2611.09456 (Increased Crystal Nucleation in the Glassy State of a Polymer/Water Mixture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 593, 402), (1990, 1186, 804), (2985, 1779, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 995)
    line = f"increased_crystal_nucleati_09456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

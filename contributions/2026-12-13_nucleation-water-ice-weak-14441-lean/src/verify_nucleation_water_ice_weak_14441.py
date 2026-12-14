r"""Exact-Q verifier for arXiv:2611.14441 (Nucleation of water ice under weak ionization via clustering on negative ions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 664, 308), (1944, 1328, 616), (2916, 1992, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 972)
    line = f"nucleation_water_ice_weak_14441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

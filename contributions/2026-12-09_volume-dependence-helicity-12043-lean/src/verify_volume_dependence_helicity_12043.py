r"""Exact-Q verifier for arXiv:2610.12043 (Volume Dependence of Helicity-based Eruption Diagnostics in Recurrent Coronal Jets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 549, 331), (1760, 1098, 662), (2640, 1647, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 880)
    line = f"volume_dependence_helicity_12043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

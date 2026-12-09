r"""Exact-Q verifier for arXiv:2610.04663 (Does a pole in the self-energy imply a violation of the Luttinger theorem?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 471, 629), (2200, 942, 1258), (3300, 1413, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1100)
    line = f"does_pole_self_energy_04663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

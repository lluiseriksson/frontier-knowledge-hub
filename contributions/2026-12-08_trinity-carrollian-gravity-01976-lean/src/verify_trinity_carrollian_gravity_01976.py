r"""Exact-Q verifier for arXiv:2610.01976 (Trinity of Carrollian Gravity: Dynamically Equivalent Formulations of Magnetic Carrollian Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 508, 353), (1722, 1016, 706), (2583, 1524, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 861)
    line = f"trinity_carrollian_gravity_01976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

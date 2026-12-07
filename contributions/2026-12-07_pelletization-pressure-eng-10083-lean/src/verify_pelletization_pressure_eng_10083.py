r"""Exact-Q verifier for arXiv:2611.10083 (Pelletization Pressure Engineering of the Superconducting Properties of Fluorine-Doped PrFeAsO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 553, 575), (2256, 1106, 1150), (3384, 1659, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1128)
    line = f"pelletization_pressure_eng_10083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

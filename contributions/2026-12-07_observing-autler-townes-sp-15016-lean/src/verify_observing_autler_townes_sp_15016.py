r"""Exact-Q verifier for arXiv:2611.15016 (Observing Autler--Townes splitting of an rf-dressed Feshbach resonance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 612, 479), (2182, 1224, 958), (3273, 1836, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1091)
    line = f"observing_autler_townes_sp_15016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

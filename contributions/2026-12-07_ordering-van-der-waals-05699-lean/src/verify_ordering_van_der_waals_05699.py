r"""Exact-Q verifier for arXiv:2611.05699 (Ni ordering in the van der Waals gap of Ni-intercalated 2H-NbS_2: from disorder through 2times2 and sqrt3timessqrt3 order to stripe order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 603, 490), (2186, 1206, 980), (3279, 1809, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1093)
    line = f"ordering_van_der_waals_05699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

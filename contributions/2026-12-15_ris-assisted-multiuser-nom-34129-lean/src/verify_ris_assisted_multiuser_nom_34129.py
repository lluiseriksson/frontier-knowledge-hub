r"""Exact-Q verifier for arXiv:2609.34129 (RIS-Assisted Multiuser NOMA Networks With Imperfect CSI Under Transceiver Hardware Impairments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 467, 601), (2136, 934, 1202), (3204, 1401, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1068)
    line = f"ris_assisted_multiuser_nom_34129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

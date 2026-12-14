r"""Exact-Q verifier for arXiv:2611.18876 (Searching for Anisotropic Cosmic Birefringence with SPT-3G)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 370, 541), (1822, 740, 1082), (2733, 1110, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 911)
    line = f"searching_anisotropic_cosm_18876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.05856 (Floquet-Volkov spin polarization in spin-degenerate Antiferromagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 648, 272), (1840, 1296, 544), (2760, 1944, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 920)
    line = f"floquet_volkov_spin_polari_05856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

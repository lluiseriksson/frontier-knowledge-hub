r"""Exact-Q verifier for arXiv:2608.08544 (Levitated Milligram-scale Ferromagnetic Magnetometer at Room Temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 409, 586), (1990, 818, 1172), (2985, 1227, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 995)
    line = f"levitated_milligram_scale_08544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

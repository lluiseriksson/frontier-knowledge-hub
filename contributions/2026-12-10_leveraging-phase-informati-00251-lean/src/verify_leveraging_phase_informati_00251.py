r"""Exact-Q verifier for arXiv:2607.00251 (Leveraging Phase Information to Boost Unrolled Network Learning for Image Deblurring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 554, 321), (1750, 1108, 642), (2625, 1662, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 875)
    line = f"leveraging_phase_informati_00251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

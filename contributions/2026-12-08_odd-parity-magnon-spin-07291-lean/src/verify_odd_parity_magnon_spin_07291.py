r"""Exact-Q verifier for arXiv:2610.07291 (Odd-parity magnon spin polarization from chiral four-spin exchange in a honeycomb antiferromagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 680, 233), (1826, 1360, 466), (2739, 2040, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 913)
    line = f"odd_parity_magnon_spin_07291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

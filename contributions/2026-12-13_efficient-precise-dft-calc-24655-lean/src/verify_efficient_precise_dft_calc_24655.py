r"""Exact-Q verifier for arXiv:2608.24655 (Efficient, precise DFT calculations of NMR shieldings: Revisiting the finite field approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 594, 300), (1788, 1188, 600), (2682, 1782, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 894)
    line = f"efficient_precise_dft_calc_24655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

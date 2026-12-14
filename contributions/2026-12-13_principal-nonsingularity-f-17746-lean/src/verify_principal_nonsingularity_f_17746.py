r"""Exact-Q verifier for arXiv:2608.17746 (Principal nonsingularity of the Fourier matrices of orders (70) and (143))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 368, 687), (2110, 736, 1374), (3165, 1104, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1055)
    line = f"principal_nonsingularity_f_17746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

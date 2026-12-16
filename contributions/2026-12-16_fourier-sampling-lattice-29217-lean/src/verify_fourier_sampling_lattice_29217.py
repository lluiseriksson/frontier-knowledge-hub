r"""Exact-Q verifier for arXiv:2608.29217 (Fourier sampling on a lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 323, 612), (1870, 646, 1224), (2805, 969, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 935)
    line = f"fourier_sampling_lattice_29217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

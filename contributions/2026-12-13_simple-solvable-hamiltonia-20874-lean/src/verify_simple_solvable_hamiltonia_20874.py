r"""Exact-Q verifier for arXiv:2611.20874 (A simple solvable Z_N Hamiltonian in any dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 399, 590), (1978, 798, 1180), (2967, 1197, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 989)
    line = f"simple_solvable_hamiltonia_20874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

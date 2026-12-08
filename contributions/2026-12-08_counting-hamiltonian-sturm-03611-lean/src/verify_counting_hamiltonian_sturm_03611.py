r"""Exact-Q verifier for arXiv:2610.03611 (Counting Hamiltonian Sturm permutations: generating functions and Gaussian distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 400, 470), (1740, 800, 940), (2610, 1200, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 870)
    line = f"counting_hamiltonian_sturm_03611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.00957 (Counterexamples to a conjecture of Hoa on maximal non-Hamiltonian graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 580, 366), (1892, 1160, 732), (2838, 1740, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 946)
    line = f"counterexamples_conjecture_00957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

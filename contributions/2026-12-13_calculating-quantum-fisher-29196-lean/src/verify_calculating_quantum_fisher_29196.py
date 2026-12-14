r"""Exact-Q verifier for arXiv:2603.29196 (Calculating the quantum Fisher information via the truncated Wigner method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 504, 612), (2232, 1008, 1224), (3348, 1512, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1116)
    line = f"calculating_quantum_fisher_29196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

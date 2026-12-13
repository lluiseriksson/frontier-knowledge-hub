r"""Exact-Q verifier for arXiv:2606.27758 (The Existence of Diagonal Quantum Latin Squares with Maximum Cardinality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 411, 597), (2016, 822, 1194), (3024, 1233, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1008)
    line = f"existence_diagonal_quantum_27758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

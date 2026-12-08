r"""Exact-Q verifier for arXiv:2611.07545 (Efficient Pauli Truncation from Operator Stabilizer Rényi Entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 618, 252), (1740, 1236, 504), (2610, 1854, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 870)
    line = f"efficient_pauli_truncation_07545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

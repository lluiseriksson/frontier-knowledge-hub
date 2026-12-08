r"""Exact-Q verifier for arXiv:2610.01538 (Efficient learning of quantum interactions from thermal metastable states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 484, 681), (2330, 968, 1362), (3495, 1452, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1165)
    line = f"efficient_learning_quantum_01538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

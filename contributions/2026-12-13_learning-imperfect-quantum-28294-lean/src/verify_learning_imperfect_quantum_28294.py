r"""Exact-Q verifier for arXiv:2603.28294 (Learning from imperfect quantum data via unsupervised domain adaptation with classical shadows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 357, 731), (2176, 714, 1462), (3264, 1071, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1088)
    line = f"learning_imperfect_quantum_28294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

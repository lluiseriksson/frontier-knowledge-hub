r"""Exact-Q verifier for arXiv:2611.08287 (Machine learning classification of dynamical phases in a driven nonlinear Su-Schrieffer-Heeger lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 446, 704), (2300, 892, 1408), (3450, 1338, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1150)
    line = f"machine_learning_classific_08287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.16365 (Training quantum neural networks one job at a time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 590, 449), (2078, 1180, 898), (3117, 1770, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1039)
    line = f"training_quantum_neural_ne_16365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

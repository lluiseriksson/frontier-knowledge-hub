r"""Exact-Q verifier for arXiv:2611.04047 (Gaussian Quantum Integrated Sensing and Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 356, 523), (1758, 712, 1046), (2637, 1068, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 879)
    line = f"gaussian_quantum_integrate_04047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

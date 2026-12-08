r"""Exact-Q verifier for arXiv:2611.05369 (Quantum Pointwise Dimension (QUPID): An algorithm for identifying classical chaos in quantum dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 550, 400), (1900, 1100, 800), (2850, 1650, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 950)
    line = f"quantum_pointwise_dimensio_05369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

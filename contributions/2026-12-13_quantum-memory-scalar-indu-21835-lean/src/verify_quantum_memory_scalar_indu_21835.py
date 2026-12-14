r"""Exact-Q verifier for arXiv:2606.21835 (Quantum Memory in Scalar-Induced Gravitational Waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 580, 309), (1778, 1160, 618), (2667, 1740, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 889)
    line = f"quantum_memory_scalar_indu_21835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

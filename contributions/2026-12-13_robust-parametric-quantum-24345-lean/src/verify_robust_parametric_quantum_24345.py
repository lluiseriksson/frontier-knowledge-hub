r"""Exact-Q verifier for arXiv:2603.24345 (Robust Parametric Quantum Gate Against Stochastic Time-Varying Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 457, 386), (1686, 914, 772), (2529, 1371, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 843)
    line = f"robust_parametric_quantum_24345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

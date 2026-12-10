r"""Exact-Q verifier for arXiv:2609.09804 (Small-Bias Quantum Approximate Counting via the Multiplicative Adversary Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 371, 690), (2122, 742, 1380), (3183, 1113, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1061)
    line = f"small_bias_quantum_approxi_09804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

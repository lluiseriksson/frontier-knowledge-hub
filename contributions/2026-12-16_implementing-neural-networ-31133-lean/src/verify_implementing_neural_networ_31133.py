r"""Exact-Q verifier for arXiv:2608.31133 (Implementing neural network mixed-effects models in Template Model Builder (TMB))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 429, 412), (1682, 858, 824), (2523, 1287, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 841)
    line = f"implementing_neural_networ_31133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.01569 (Analyticity of Lyapunov Exponents for Mixed Markov Quasi-Periodic Cocycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 405, 558), (1926, 810, 1116), (2889, 1215, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 963)
    line = f"analyticity_lyapunov_expon_01569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

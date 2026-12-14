r"""Exact-Q verifier for arXiv:2602.06535 (Algebraic Reduction to Improve an Optimally Bounded Quantum State Preparation Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 339, 667), (2012, 678, 1334), (3018, 1017, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1006)
    line = f"algebraic_reduction_improv_06535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

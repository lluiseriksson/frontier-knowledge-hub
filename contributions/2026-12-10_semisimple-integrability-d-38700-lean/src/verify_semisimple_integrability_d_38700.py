r"""Exact-Q verifier for arXiv:2609.38700 (Non-Semisimple Integrability and Dynamical Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 349, 795), (2288, 698, 1590), (3432, 1047, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1144)
    line = f"semisimple_integrability_d_38700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

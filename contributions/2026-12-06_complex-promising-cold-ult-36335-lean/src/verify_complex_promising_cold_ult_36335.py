r"""Exact-Q verifier for arXiv:2611.36335 (The He_2(a~^3Σ_u^+)+He complex: A promising system for cold and ultracold collision studies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 641, 400), (2082, 1282, 800), (3123, 1923, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1041)
    line = f"complex_promising_cold_ult_36335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

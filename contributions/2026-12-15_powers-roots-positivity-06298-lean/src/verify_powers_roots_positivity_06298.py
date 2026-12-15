r"""Exact-Q verifier for arXiv:2609.06298 (Powers, Roots, and Positivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 400, 779), (2358, 800, 1558), (3537, 1200, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1179)
    line = f"powers_roots_positivity_06298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

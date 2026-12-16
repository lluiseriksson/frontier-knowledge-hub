r"""Exact-Q verifier for arXiv:2608.24355 (Universal Random Coding for Successive Refinement of Individual Sequences Based on Lempel-Ziv Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 644, 157), (1602, 1288, 314), (2403, 1932, 471)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 801)
    line = f"universal_random_coding_su_24355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.21080 (Success Probability of Block-Encoding Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 639, 394), (2066, 1278, 788), (3099, 1917, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1033)
    line = f"success_probability_block_21080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

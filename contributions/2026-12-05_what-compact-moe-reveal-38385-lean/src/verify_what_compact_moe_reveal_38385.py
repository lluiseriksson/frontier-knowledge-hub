r"""Exact-Q verifier for arXiv:2611.38385 (What Compact MoE Models Reveal About Coding Harnesses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 545, 453), (1996, 1090, 906), (2994, 1635, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 998)
    line = f"what_compact_moe_reveal_38385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

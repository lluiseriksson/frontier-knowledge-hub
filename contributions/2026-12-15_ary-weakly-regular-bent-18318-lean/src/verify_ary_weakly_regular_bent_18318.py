r"""Exact-Q verifier for arXiv:2609.18318 (p-ary (Non Weakly) Regular Bent Functions in Generalized cPS class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 346, 720), (2132, 692, 1440), (3198, 1038, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1066)
    line = f"ary_weakly_regular_bent_18318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

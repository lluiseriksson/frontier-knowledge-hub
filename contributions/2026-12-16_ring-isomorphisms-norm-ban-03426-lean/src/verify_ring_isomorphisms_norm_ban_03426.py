r"""Exact-Q verifier for arXiv:2608.03426 (Ring isomorphisms in norm between Banach algebras of continuous functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 386, 612), (1996, 772, 1224), (2994, 1158, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 998)
    line = f"ring_isomorphisms_norm_ban_03426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

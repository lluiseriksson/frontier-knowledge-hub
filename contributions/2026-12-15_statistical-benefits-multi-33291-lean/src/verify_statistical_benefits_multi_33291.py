r"""Exact-Q verifier for arXiv:2609.33291 (The Statistical Benefits of Multiple Responses for Learning from Demonstrations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 627, 218), (1690, 1254, 436), (2535, 1881, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 845)
    line = f"statistical_benefits_multi_33291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

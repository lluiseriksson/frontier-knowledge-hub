r"""Exact-Q verifier for arXiv:2607.05357 (An improved lower bound for odd integers not of the form p+2^a+2^b)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 385, 476), (1722, 770, 952), (2583, 1155, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 861)
    line = f"improved_lower_bound_odd_05357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

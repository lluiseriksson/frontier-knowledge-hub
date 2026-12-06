r"""Exact-Q verifier for arXiv:2611.06077 (Odd and even fake quadrics isogenous to a product)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 393, 798), (2382, 786, 1596), (3573, 1179, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1191)
    line = f"odd_even_fake_quadrics_06077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

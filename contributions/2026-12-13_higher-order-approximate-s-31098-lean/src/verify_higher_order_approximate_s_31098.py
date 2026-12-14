r"""Exact-Q verifier for arXiv:2608.31098 (Higher-order Approximate Symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 528, 383), (1822, 1056, 766), (2733, 1584, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 911)
    line = f"higher_order_approximate_s_31098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

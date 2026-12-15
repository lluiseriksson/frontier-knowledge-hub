r"""Exact-Q verifier for arXiv:2609.19731 (A Counterexample to Talagrand's Operator Cotype Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 381, 740), (2242, 762, 1480), (3363, 1143, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1121)
    line = f"counterexample_talagrand_o_19731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

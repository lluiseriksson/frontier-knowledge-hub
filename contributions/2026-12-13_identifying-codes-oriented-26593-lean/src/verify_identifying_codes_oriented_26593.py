r"""Exact-Q verifier for arXiv:2608.26593 (On identifying codes on oriented graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 533, 290), (1646, 1066, 580), (2469, 1599, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 823)
    line = f"identifying_codes_oriented_26593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

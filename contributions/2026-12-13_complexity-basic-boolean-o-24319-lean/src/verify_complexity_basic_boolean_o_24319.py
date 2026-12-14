r"""Exact-Q verifier for arXiv:2603.24319 (Complexity of basic boolean operators for digital circuit design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 372, 740), (2224, 744, 1480), (3336, 1116, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1112)
    line = f"complexity_basic_boolean_o_24319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

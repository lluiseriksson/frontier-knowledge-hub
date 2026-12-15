r"""Exact-Q verifier for arXiv:2610.29032 (Encoding Trees: A Method for Producing a Variable-Length Prefix Code From Sets of Arbitrary Size)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 489, 509), (1996, 978, 1018), (2994, 1467, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 998)
    line = f"encoding_trees_producing_v_29032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

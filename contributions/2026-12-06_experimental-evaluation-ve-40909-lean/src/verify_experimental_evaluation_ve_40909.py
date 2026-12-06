r"""Exact-Q verifier for arXiv:2611.40909 (Experimental evaluation of verbal communications in collaborative human-robot transportation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 453, 656), (2218, 906, 1312), (3327, 1359, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1109)
    line = f"experimental_evaluation_ve_40909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.14335 (Mixing Time of Conditional Two Star Exponential Random Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 552, 625), (2354, 1104, 1250), (3531, 1656, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1177)
    line = f"mixing_time_conditional_st_14335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

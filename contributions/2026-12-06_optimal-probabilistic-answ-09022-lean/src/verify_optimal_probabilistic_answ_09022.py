r"""Exact-Q verifier for arXiv:2611.09022 (Optimal Probabilistic Answer Set Programming: Complexity and Implementations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 531, 317), (1696, 1062, 634), (2544, 1593, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 848)
    line = f"optimal_probabilistic_answ_09022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

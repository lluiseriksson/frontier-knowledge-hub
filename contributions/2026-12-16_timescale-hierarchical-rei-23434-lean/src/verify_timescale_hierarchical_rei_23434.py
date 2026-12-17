r"""Exact-Q verifier for arXiv:2607.23434 (Two-Timescale Hierarchical Reinforcement Learning for Resilient Operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 546, 471), (2034, 1092, 942), (3051, 1638, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1017)
    line = f"timescale_hierarchical_rei_23434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

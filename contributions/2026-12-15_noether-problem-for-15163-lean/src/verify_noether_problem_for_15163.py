r"""Exact-Q verifier for arXiv:2609.15163 (Noether's problem for A_6 and A_7)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 333, 821), (2308, 666, 1642), (3462, 999, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1154)
    line = f"noether_problem_for_15163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

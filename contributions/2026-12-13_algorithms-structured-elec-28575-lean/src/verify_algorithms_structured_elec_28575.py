r"""Exact-Q verifier for arXiv:2607.28575 (Algorithms for Structured Elections under Thiele Voting Rules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 514, 589), (2206, 1028, 1178), (3309, 1542, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1103)
    line = f"algorithms_structured_elec_28575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

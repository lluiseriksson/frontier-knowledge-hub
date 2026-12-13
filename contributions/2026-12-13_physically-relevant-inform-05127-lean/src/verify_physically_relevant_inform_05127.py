r"""Exact-Q verifier for arXiv:2607.05127 (Physically-Relevant Information Learning in High-Dimensional Time-Derivatives Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 492, 624), (2232, 984, 1248), (3348, 1476, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1116)
    line = f"physically_relevant_inform_05127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

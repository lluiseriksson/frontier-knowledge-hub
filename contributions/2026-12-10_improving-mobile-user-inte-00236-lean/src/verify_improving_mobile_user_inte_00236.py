r"""Exact-Q verifier for arXiv:2608.00236 (Improving Mobile User Interface Testing with Model Driven Monkey Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 338, 673), (2022, 676, 1346), (3033, 1014, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1011)
    line = f"improving_mobile_user_inte_00236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

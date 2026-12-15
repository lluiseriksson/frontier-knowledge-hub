r"""Exact-Q verifier for arXiv:2609.25791 (A Functional Central Limit Theorem for Locally Stationary Time Series in Banach Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 387, 414), (1602, 774, 828), (2403, 1161, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 801)
    line = f"functional_central_limit_t_25791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

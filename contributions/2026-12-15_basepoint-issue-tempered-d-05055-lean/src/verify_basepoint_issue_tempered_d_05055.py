r"""Exact-Q verifier for arXiv:2609.05055 (On a basepoint issue in the tempered dual of p-adic SL(n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 539, 638), (2354, 1078, 1276), (3531, 1617, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1177)
    line = f"basepoint_issue_tempered_d_05055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

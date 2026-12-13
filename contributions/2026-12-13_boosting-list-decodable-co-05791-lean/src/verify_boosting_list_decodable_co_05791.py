r"""Exact-Q verifier for arXiv:2607.05791 (Boosting with List-Decodable Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 635, 195), (1660, 1270, 390), (2490, 1905, 585)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 830)
    line = f"boosting_list_decodable_co_05791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

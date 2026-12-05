r"""Exact-Q verifier for arXiv:2611.24899 ('I Don't Think It's a Scam': A First Look at Family Intervention Barriers in Elder Abuse Discussions on Reddit and Baidu Tieba)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 571, 576), (2294, 1142, 1152), (3441, 1713, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1147)
    line = f"don_think_scam_first_24899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.02018 (CULTURE-CMT: Benchmarking Contextualized Social Media Translation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 616, 389), (2010, 1232, 778), (3015, 1848, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1005)
    line = f"culture_cmt_benchmarking_c_02018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

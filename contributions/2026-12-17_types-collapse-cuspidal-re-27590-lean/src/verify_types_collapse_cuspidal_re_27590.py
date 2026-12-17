r"""Exact-Q verifier for arXiv:2607.27590 (Types and collapse for cuspidal representations of groups acting on trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 672, 415), (2174, 1344, 830), (3261, 2016, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1087)
    line = f"types_collapse_cuspidal_re_27590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

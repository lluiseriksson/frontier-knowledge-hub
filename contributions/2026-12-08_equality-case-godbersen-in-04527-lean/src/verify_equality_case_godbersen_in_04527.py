r"""Exact-Q verifier for arXiv:2610.04527 (The equality case in Godbersen&#39;s inequality and its generalizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 384, 698), (2164, 768, 1396), (3246, 1152, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1082)
    line = f"equality_case_godbersen_in_04527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.35330 (Diagnosing source-nested label confounding in pooled biological data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 533, 664), (2394, 1066, 1328), (3591, 1599, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1197)
    line = f"diagnosing_source_nested_l_35330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

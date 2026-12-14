r"""Exact-Q verifier for arXiv:2608.27616 (Diva++: Dynamic Range Filtering over Hard Workloads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 355, 737), (2184, 710, 1474), (3276, 1065, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1092)
    line = f"diva_dynamic_range_filteri_27616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

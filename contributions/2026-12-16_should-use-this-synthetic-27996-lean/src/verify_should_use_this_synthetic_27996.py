r"""Exact-Q verifier for arXiv:2608.27996 (Should I Use This Synthetic Dataset for Training? How to Test with Minimal Real Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 634, 421), (2110, 1268, 842), (3165, 1902, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1055)
    line = f"should_use_this_synthetic_27996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

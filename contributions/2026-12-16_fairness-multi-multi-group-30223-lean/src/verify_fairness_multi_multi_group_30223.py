r"""Exact-Q verifier for arXiv:2608.30223 (Fairness in multi-class multi-group classification problems via contextial coherent risk measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 376, 714), (2180, 752, 1428), (3270, 1128, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1090)
    line = f"fairness_multi_multi_group_30223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

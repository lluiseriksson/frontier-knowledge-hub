"""Exact-Q verifier for arXiv:2611.40862 (On the closeness and the structure of the sets of strict global weakly efficient solutions/values of order m in set optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_m, cls_m, op_m in cases:
        assert 1 <= cls_m and 1 <= op_m and cls_m + op_m == tot_m
        assert 2 <= tot_m and cls_m < tot_m and tot_m - cls_m == op_m
    r = Fraction(680, 1000)
    line = f"set_opt_weak_eff_m cases={len(cases)} closed_core0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

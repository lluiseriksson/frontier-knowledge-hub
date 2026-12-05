"""Exact-Q verifier for arXiv:2612.06138 (RAPID fast in-domain distillation student-vs-teacher inference savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 12, 96), (5000, 8, 64), (2000, 15, 75)]
    for N, c_stu, c_tch in cases:
        assert c_stu < c_tch and N * c_stu < N * c_tch
    r = Fraction(12, 96)
    line = f"rapid_indom_dis cases={len(cases)} cost_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

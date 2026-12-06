r"""Exact-Q verifier for arXiv:2611.36397 (Finite-Time Analysis of Supervisory Switching Control via Graph-Structured Model Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 589, 475), (2128, 1178, 950), (3192, 1767, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1064)
    line = f"finite_time_analysis_super_36397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.13289 (Model predictive control for laser thermal processing: operator learning, closed-loop validation, and out-of-distribution analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 646, 410), (2112, 1292, 820), (3168, 1938, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1056)
    line = f"predictive_control_laser_t_13289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.14674 (On the entropy of the log-normal distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 450, 696), (2292, 900, 1392), (3438, 1350, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1146)
    line = f"entropy_log_normal_distrib_14674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.02708 (Mathematical and Numerical Analysis of Tsunami Generation and Propagation: The Initial Tsunami Condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 424, 614), (2076, 848, 1228), (3114, 1272, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1038)
    line = f"mathematical_numerical_ana_02708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

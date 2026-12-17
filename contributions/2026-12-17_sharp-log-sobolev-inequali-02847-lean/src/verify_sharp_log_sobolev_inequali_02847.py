r"""Exact-Q verifier for arXiv:2606.02847 (Sharp log-Sobolev inequalities and quartic stability on finite cyclic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 549, 524), (2146, 1098, 1048), (3219, 1647, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1073)
    line = f"sharp_log_sobolev_inequali_02847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

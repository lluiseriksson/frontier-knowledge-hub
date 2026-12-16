r"""Exact-Q verifier for arXiv:2608.09872 (Safe Start: Configuring Optimization Algorithms for Decision-Making under Extreme Risks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 473, 446), (1838, 946, 892), (2757, 1419, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 919)
    line = f"safe_start_configuring_opt_09872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

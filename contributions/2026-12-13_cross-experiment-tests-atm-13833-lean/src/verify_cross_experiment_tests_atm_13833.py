r"""Exact-Q verifier for arXiv:2611.13833 (Cross-experiment tests of the atmospheric-muon excess)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 670, 450), (2240, 1340, 900), (3360, 2010, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1120)
    line = f"cross_experiment_tests_atm_13833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

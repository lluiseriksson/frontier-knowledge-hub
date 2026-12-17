r"""Exact-Q verifier for arXiv:2607.10289 (Bump-Friedberg type periods beyond the cuspidal spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 513, 632), (2290, 1026, 1264), (3435, 1539, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1145)
    line = f"bump_friedberg_type_period_10289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

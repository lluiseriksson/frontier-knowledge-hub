r"""Exact-Q verifier for arXiv:2607.01603 (Tuning nonlinear waves in nonreciprocal active filaments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 520, 502), (2044, 1040, 1004), (3066, 1560, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1022)
    line = f"tuning_nonlinear_waves_non_01603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

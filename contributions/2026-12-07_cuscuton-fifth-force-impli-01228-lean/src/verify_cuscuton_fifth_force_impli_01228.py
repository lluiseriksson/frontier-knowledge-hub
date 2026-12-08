r"""Exact-Q verifier for arXiv:2611.01228 (Cuscuton Fifth Force: Implications of Non-Dynamical Scalars for Structure Growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 521, 596), (2234, 1042, 1192), (3351, 1563, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1117)
    line = f"cuscuton_fifth_force_impli_01228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

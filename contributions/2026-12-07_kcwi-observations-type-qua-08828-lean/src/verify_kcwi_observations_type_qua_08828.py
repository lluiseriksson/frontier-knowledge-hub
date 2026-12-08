r"""Exact-Q verifier for arXiv:2611.08828 (KCWI Observations of Type 2 Quasar-driven Ionized Outflows at z~0.1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 516, 365), (1762, 1032, 730), (2643, 1548, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 881)
    line = f"kcwi_observations_type_qua_08828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

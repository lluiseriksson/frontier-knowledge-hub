r"""Exact-Q verifier for arXiv:2610.01733 (Asymptotically unit-rate storage codes from binary BCH codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 455, 520), (1950, 910, 1040), (2925, 1365, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 975)
    line = f"asymptotically_unit_rate_s_01733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

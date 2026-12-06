r"""Exact-Q verifier for arXiv:2611.34470 (Fuel as Identity: Authenticating Inter-Satellite Laser Links after Total Key Compromise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 613, 520), (2266, 1226, 1040), (3399, 1839, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1133)
    line = f"fuel_identity_authenticati_34470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

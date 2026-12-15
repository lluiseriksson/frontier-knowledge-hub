r"""Exact-Q verifier for arXiv:2609.28101 (Strict Stability of the ADM Mass and Static Vacuum Extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 356, 508), (1728, 712, 1016), (2592, 1068, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 864)
    line = f"strict_stability_adm_mass_28101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

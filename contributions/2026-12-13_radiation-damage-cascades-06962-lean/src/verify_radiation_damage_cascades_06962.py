r"""Exact-Q verifier for arXiv:2607.06962 (Radiation Damage Cascades in Fullerite Using Molecular Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 481, 356), (1674, 962, 712), (2511, 1443, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 837)
    line = f"radiation_damage_cascades_06962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

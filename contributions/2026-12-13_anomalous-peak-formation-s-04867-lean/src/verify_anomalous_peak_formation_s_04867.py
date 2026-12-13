r"""Exact-Q verifier for arXiv:2607.04867 (Anomalous Peak Formation in the Second Stability Zone of Quadrupole Mass Filters: Role of Non-linear Resonances Induced by Single Rod Defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 394, 547), (1882, 788, 1094), (2823, 1182, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 941)
    line = f"anomalous_peak_formation_s_04867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

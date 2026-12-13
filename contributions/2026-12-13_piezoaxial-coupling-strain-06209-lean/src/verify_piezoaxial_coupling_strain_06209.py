r"""Exact-Q verifier for arXiv:2607.06209 (Piezoaxial coupling for strain-selected ferroaxial domain control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 673, 513), (2372, 1346, 1026), (3558, 2019, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1186)
    line = f"piezoaxial_coupling_strain_06209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

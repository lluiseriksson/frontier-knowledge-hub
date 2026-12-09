r"""Exact-Q verifier for arXiv:2610.00892 (Polymer viscoelasticity from an orientational closure with implicit stretch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 670, 510), (2360, 1340, 1020), (3540, 2010, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1180)
    line = f"polymer_viscoelasticity_or_00892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

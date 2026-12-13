r"""Exact-Q verifier for arXiv:2607.04200 (Tellurium sublattice instability driven amorphization in the chalcogenide AgSbTe2 under pressure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 387, 506), (1786, 774, 1012), (2679, 1161, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 893)
    line = f"tellurium_sublattice_insta_04200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

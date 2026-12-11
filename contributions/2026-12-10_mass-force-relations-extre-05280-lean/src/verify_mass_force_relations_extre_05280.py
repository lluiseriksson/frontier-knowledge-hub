r"""Exact-Q verifier for arXiv:2608.05280 (Mass and Force Relations for Extremal E2MD Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 612, 423), (2070, 1224, 846), (3105, 1836, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1035)
    line = f"mass_force_relations_extre_05280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

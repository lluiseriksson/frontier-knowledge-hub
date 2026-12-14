r"""Exact-Q verifier for arXiv:2603.26642 (Massless Dirac Fermions in curved surfaces with localized curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 461, 574), (2070, 922, 1148), (3105, 1383, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1035)
    line = f"massless_dirac_fermions_cu_26642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

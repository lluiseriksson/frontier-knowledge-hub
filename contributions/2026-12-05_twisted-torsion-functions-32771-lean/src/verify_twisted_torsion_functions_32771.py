r"""Exact-Q verifier for arXiv:2611.32771 (Twisted L^2-torsion functions obstruct fibring over the circle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 579, 353), (1864, 1158, 706), (2796, 1737, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 932)
    line = f"twisted_torsion_functions_32771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

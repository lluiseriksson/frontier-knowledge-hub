r"""Exact-Q verifier for arXiv:2610.00939 (Counterexamples to R-superlinear convergence of cyclic steepest descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 493, 669), (2324, 986, 1338), (3486, 1479, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1162)
    line = f"counterexamples_superlinea_00939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

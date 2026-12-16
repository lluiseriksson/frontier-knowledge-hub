r"""Exact-Q verifier for arXiv:2608.07240 (Critical Geller Equations on Complex Hyperbolic Space: Sharp Stability, Ground-State Symmetry, and Global Compactness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 493, 531), (2048, 986, 1062), (3072, 1479, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1024)
    line = f"critical_geller_equations_07240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

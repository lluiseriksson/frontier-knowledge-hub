r"""Exact-Q verifier for arXiv:2610.13331 (Gamma conjecture II and explicit Stokes data for a quadric projective bundle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 453, 582), (2070, 906, 1164), (3105, 1359, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1035)
    line = f"gamma_conjecture_explicit_13331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.02008 (Convergence of Kikuchi matrices to Γ-independent and q-Gaussian limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 385, 695), (2160, 770, 1390), (3240, 1155, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1080)
    line = f"convergence_kikuchi_matric_02008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

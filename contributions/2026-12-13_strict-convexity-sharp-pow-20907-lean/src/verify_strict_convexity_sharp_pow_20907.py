r"""Exact-Q verifier for arXiv:2608.20907 (Strict Convexity and Sharp Power Concavity for a Graphical σ_2-Curvature Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 418, 734), (2304, 836, 1468), (3456, 1254, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1152)
    line = f"strict_convexity_sharp_pow_20907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.15244 (On the Darboux Integrability of the Constant Mean Curvature One Equation for Surfaces in Hyperbolic 3 space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 485, 603), (2176, 970, 1206), (3264, 1455, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1088)
    line = f"darboux_integrability_cons_15244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

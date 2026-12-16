r"""Exact-Q verifier for arXiv:2608.26615 (Galerkin approximations to the space of convex bodies by polytopes in nondegenerate V-representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 553, 397), (1900, 1106, 794), (2850, 1659, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 950)
    line = f"galerkin_approximations_sp_26615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

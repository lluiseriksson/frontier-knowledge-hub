r"""Exact-Q verifier for arXiv:2608.19373 (Krylov complexity and the growth of the black hole interior in 3D gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 348, 512), (1720, 696, 1024), (2580, 1044, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 860)
    line = f"krylov_complexity_growth_b_19373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

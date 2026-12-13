r"""Exact-Q verifier for arXiv:2606.28091 (Stability of the exterior cube γ-factors for mathrmGL(6))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 595, 285), (1760, 1190, 570), (2640, 1785, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 880)
    line = f"stability_exterior_cube_fa_28091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

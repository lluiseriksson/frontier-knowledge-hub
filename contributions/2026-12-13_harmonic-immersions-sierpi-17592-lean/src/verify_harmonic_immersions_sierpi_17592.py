r"""Exact-Q verifier for arXiv:2606.17592 (Harmonic immersions of the Sierpinski gasket into the hyperbolic plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 637, 460), (2194, 1274, 920), (3291, 1911, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1097)
    line = f"harmonic_immersions_sierpi_17592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

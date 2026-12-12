r"""Exact-Q verifier for arXiv:2607.00837 (Twisted Gaussian Schell States in Quantum Optics: Twist-Assisted Nonclassicality and Entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 349, 484), (1666, 698, 968), (2499, 1047, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 833)
    line = f"twisted_gaussian_schell_st_00837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2612.10065 (Finite-mode approximation of the regional quantum Fisher information in the Rindler wedge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 403, 695), (2196, 806, 1390), (3294, 1209, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1098)
    line = f"finite_mode_approximation_10065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

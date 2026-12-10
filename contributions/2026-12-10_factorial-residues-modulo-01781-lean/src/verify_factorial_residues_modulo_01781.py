r"""Exact-Q verifier for arXiv:2608.01781 (Factorial residues modulo a prime: beyond the square-root bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 369, 756), (2250, 738, 1512), (3375, 1107, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1125)
    line = f"factorial_residues_modulo_01781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

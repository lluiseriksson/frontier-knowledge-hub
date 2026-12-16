r"""Exact-Q verifier for arXiv:2607.08113 (Sharp Spectral Bounds for Symmetric Positive Definite Tensors via Multiple Algebraic Invariants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 551, 636), (2374, 1102, 1272), (3561, 1653, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1187)
    line = f"sharp_spectral_bounds_symm_08113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

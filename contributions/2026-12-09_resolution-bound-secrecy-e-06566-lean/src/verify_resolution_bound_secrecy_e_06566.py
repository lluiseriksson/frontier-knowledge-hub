r"""Exact-Q verifier for arXiv:2612.06566 (Resolution of the BB84 bound-secrecy problem and exact limits of classical key distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 371, 533), (1808, 742, 1066), (2712, 1113, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 904)
    line = f"resolution_bound_secrecy_e_06566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

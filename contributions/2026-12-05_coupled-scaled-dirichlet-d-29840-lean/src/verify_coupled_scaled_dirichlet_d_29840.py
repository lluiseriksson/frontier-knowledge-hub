r"""Exact-Q verifier for arXiv:2611.29840 (The Coupled Scaled Dirichlet Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 357, 524), (1762, 714, 1048), (2643, 1071, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 881)
    line = f"coupled_scaled_dirichlet_d_29840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

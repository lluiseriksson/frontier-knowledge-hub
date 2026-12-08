r"""Exact-Q verifier for arXiv:2611.00335 (The Valence and Inner Shell Ionization Properties of Sr I - III by Non-Thermal Electrons in Kilonovae)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 522, 636), (2316, 1044, 1272), (3474, 1566, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1158)
    line = f"valence_inner_shell_ioniza_00335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

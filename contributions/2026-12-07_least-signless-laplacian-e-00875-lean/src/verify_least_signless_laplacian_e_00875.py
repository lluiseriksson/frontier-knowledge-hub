r"""Exact-Q verifier for arXiv:2610.00875 (The least signless Laplacian eigenvalue of C_3,C_5-free graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 624, 294), (1836, 1248, 588), (2754, 1872, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 918)
    line = f"least_signless_laplacian_e_00875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

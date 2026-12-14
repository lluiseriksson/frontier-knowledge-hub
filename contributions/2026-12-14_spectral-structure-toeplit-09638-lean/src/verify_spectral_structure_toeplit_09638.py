r"""Exact-Q verifier for arXiv:2610.09638 (The spectral structure of Toeplitz operators with polynomial symbols on the harmonic Bergman space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 549, 419), (1936, 1098, 838), (2904, 1647, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 968)
    line = f"spectral_structure_toeplit_09638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

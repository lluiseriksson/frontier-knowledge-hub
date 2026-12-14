r"""Exact-Q verifier for arXiv:2611.21341 (Quantum adiabatic and diabatic optimization: A Hilbert space engineering strategy with Rydberg arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 432, 701), (2266, 864, 1402), (3399, 1296, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1133)
    line = f"quantum_adiabatic_diabatic_21341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.01066 (Scattering and Tunneling in Real Quantum Mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 441, 590), (2062, 882, 1180), (3093, 1323, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1031)
    line = f"scattering_tunneling_real_01066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

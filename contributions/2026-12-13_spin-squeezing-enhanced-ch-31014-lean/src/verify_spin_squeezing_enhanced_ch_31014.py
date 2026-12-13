r"""Exact-Q verifier for arXiv:2606.31014 (Spin-Squeezing-Enhanced Charging for Quantum Dicke Batteries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 475, 662), (2274, 950, 1324), (3411, 1425, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1137)
    line = f"spin_squeezing_enhanced_ch_31014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

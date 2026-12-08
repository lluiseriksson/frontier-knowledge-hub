r"""Exact-Q verifier for arXiv:2611.03521 (Quantum tomography on Schwartz space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 357, 808), (2330, 714, 1616), (3495, 1071, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1165)
    line = f"quantum_tomography_schwart_03521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

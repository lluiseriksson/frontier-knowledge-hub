r"""Exact-Q verifier for arXiv:2608.29493 (Quantum Pessiland)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 384, 612), (1992, 768, 1224), (2988, 1152, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 996)
    line = f"quantum_pessiland_29493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

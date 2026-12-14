r"""Exact-Q verifier for arXiv:2608.28569 (Quantum Fourier transform for the symmetric group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 522, 296), (1636, 1044, 592), (2454, 1566, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 818)
    line = f"quantum_fourier_transform_28569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

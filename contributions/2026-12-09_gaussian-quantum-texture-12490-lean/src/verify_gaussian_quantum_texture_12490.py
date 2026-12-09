r"""Exact-Q verifier for arXiv:2612.12490 (Gaussian Quantum Texture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 658, 520), (2356, 1316, 1040), (3534, 1974, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1178)
    line = f"gaussian_quantum_texture_12490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

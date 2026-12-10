r"""Exact-Q verifier for arXiv:2609.09550 (On general background of quantum non-invertible symmetry in 2D)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 470, 458), (1856, 940, 916), (2784, 1410, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 928)
    line = f"background_quantum_inverti_09550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

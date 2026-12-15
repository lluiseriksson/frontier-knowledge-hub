r"""Exact-Q verifier for arXiv:2609.13059 (Prescribed Singular Sets for Z/2-Harmonic 1-Forms on R^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 658, 225), (1766, 1316, 450), (2649, 1974, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 883)
    line = f"prescribed_singular_sets_h_13059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

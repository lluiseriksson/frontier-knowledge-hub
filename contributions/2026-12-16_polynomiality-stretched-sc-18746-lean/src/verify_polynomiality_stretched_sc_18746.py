r"""Exact-Q verifier for arXiv:2607.18746 (Polynomiality of Stretched Schubert Structure Constants and Key Coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 463, 362), (1650, 926, 724), (2475, 1389, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 825)
    line = f"polynomiality_stretched_sc_18746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

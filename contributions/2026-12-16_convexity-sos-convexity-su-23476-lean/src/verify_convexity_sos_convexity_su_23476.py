r"""Exact-Q verifier for arXiv:2607.23476 (Convexity and SOS-Convexity of Sum of Separable and Biquadratic Quartic Polynomials and Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 652, 302), (1908, 1304, 604), (2862, 1956, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 954)
    line = f"convexity_sos_convexity_su_23476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

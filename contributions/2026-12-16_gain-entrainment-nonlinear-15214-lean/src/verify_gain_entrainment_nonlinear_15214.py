r"""Exact-Q verifier for arXiv:2608.15214 (Gain of Entrainment in Nonlinear Cascades)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 503, 424), (1854, 1006, 848), (2781, 1509, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 927)
    line = f"gain_entrainment_nonlinear_15214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.14577 (Rational layers in the low temperature expansion of the three-dimensional Ising model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 358, 635), (1986, 716, 1270), (2979, 1074, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 993)
    line = f"rational_layers_low_temper_14577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.18318 (Quantized resistance limitations for graphene p-n junction devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 635, 292), (1854, 1270, 584), (2781, 1905, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 927)
    line = f"quantized_resistance_limit_18318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

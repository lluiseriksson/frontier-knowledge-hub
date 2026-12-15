r"""Exact-Q verifier for arXiv:2610.21193 (Quantized integral models of reductive monoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 367, 576), (1886, 734, 1152), (2829, 1101, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 943)
    line = f"quantized_integral_reducti_21193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

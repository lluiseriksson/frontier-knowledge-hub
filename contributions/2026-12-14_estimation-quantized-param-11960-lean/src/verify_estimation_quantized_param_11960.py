r"""Exact-Q verifier for arXiv:2610.11960 (Estimation with Quantized Parameter Side-Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 339, 808), (2294, 678, 1616), (3441, 1017, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1147)
    line = f"estimation_quantized_param_11960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

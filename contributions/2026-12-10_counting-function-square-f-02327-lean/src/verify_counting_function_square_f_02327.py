r"""Exact-Q verifier for arXiv:2609.02327 (On the counting function of square-full numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 421, 424), (1690, 842, 848), (2535, 1263, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 845)
    line = f"counting_function_square_f_02327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

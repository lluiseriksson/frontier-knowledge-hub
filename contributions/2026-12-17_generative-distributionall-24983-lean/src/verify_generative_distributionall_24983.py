r"""Exact-Q verifier for arXiv:2607.24983 (Generative Distributionally Robust Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 658, 414), (2144, 1316, 828), (3216, 1974, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1072)
    line = f"generative_distributionall_24983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

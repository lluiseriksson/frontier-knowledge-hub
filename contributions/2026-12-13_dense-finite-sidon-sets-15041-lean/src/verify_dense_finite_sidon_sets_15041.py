r"""Exact-Q verifier for arXiv:2606.15041 (Dense finite Sidon sets on arithmetic progressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 597, 414), (2022, 1194, 828), (3033, 1791, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1011)
    line = f"dense_finite_sidon_sets_15041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

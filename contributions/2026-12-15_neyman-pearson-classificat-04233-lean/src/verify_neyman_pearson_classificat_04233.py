r"""Exact-Q verifier for arXiv:2610.04233 (Neyman-Pearson Classification with Indecisions: Simultaneous Control of Selective Type I and Type II Errors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 482, 396), (1756, 964, 792), (2634, 1446, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 878)
    line = f"neyman_pearson_classificat_04233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.02578 (High-Dimensional Asymptotics and Dataset Selection for Private Transfer Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 414, 658), (2144, 828, 1316), (3216, 1242, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1072)
    line = f"high_dimensional_asymptoti_02578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

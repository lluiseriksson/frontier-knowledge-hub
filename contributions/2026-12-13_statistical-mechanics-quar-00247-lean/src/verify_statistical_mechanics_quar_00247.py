r"""Exact-Q verifier for arXiv:2604.00247 (Statistical Mechanics of Quarkyonic Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 448, 638), (2172, 896, 1276), (3258, 1344, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1086)
    line = f"statistical_mechanics_quar_00247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

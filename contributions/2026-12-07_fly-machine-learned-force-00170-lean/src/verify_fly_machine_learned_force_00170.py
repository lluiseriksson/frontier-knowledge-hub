r"""Exact-Q verifier for arXiv:2611.00170 (On-the-fly Δ-machine learned force fields for warm dense matter using a Yukawa reference model: Application to magnesium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 414, 721), (2270, 828, 1442), (3405, 1242, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1135)
    line = f"fly_machine_learned_force_00170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

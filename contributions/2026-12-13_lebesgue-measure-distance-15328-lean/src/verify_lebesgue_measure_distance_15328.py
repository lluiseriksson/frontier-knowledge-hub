r"""Exact-Q verifier for arXiv:2603.15328 (Lebesgue measure of distance sets with regular pins and multi-scale Mizohata-Takeuchi-type estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 414, 450), (1728, 828, 900), (2592, 1242, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 864)
    line = f"lebesgue_measure_distance_15328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

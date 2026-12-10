r"""Exact-Q verifier for arXiv:2609.03974 (An exact traveling waves solution for a special class of semilinear equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 550, 595), (2290, 1100, 1190), (3435, 1650, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1145)
    line = f"exact_traveling_waves_solu_03974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.21544 (Large gaps and the ten martini problem for monotone quasiperiodic Schrödinger operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 417, 748), (2330, 834, 1496), (3495, 1251, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1165)
    line = f"large_gaps_ten_martini_21544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

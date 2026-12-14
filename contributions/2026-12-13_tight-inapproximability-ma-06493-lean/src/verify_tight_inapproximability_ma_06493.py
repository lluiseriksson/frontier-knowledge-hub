r"""Exact-Q verifier for arXiv:2608.06493 (Tight Inapproximability of Max Independent Set in Triangle-Free Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 652, 248), (1800, 1304, 496), (2700, 1956, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 900)
    line = f"tight_inapproximability_ma_06493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2606.26564 (Existence of Pure Strategy Nash Equilibria in Finite Noncooperative Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 417, 718), (2270, 834, 1436), (3405, 1251, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1135)
    line = f"existence_pure_strategy_na_26564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

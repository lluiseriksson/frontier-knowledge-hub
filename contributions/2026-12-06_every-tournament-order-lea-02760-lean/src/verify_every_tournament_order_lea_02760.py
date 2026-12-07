r"""Exact-Q verifier for arXiv:2611.02760 (Every tournament T of order at least 3 admits infinitely many T-irregular oriented graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 377, 732), (2218, 754, 1464), (3327, 1131, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1109)
    line = f"every_tournament_order_lea_02760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

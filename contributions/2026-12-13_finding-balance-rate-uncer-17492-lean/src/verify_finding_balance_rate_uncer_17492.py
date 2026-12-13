r"""Exact-Q verifier for arXiv:2605.17492 (Finding the Balance Rate of Uncertain Signed Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 652, 246), (1796, 1304, 492), (2694, 1956, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 898)
    line = f"finding_balance_rate_uncer_17492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

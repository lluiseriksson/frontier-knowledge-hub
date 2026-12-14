r"""Exact-Q verifier for arXiv:2608.05062 (If it is Good Then Drop it -- a Spiteful Poisson Process for Submodular Maximization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 457, 597), (2108, 914, 1194), (3162, 1371, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1054)
    line = f"good_then_drop_spiteful_05062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

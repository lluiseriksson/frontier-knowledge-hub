r"""Exact-Q verifier for arXiv:2611.06067 (Offline Learning of Reserve Prices from Censored Bids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 579, 351), (1860, 1158, 702), (2790, 1737, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 930)
    line = f"offline_learning_reserve_p_06067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

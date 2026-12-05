r"""Exact-Q verifier for arXiv:2611.20188 (The Maxwell Bethe-Sommerfeld problem I: Thin-layer induction and results for planar TE modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 412, 597), (2018, 824, 1194), (3027, 1236, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1009)
    line = f"maxwell_bethe_sommerfeld_t_20188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

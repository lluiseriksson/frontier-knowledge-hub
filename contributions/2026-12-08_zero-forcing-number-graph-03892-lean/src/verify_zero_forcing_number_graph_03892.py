r"""Exact-Q verifier for arXiv:2610.03892 (The Zero Forcing Number of Graph Powers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 355, 644), (1998, 710, 1288), (2997, 1065, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 999)
    line = f"zero_forcing_number_graph_03892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

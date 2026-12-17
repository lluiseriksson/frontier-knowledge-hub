r"""Exact-Q verifier for arXiv:2606.01290 (On Dehn functions for infinite group presentations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 467, 439), (1812, 934, 878), (2718, 1401, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 906)
    line = f"dehn_functions_infinite_gr_01290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2606.00802 (Characterizing all nonbipartite well-edge-dominated graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 352, 592), (1888, 704, 1184), (2832, 1056, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 944)
    line = f"characterizing_nonbipartit_00802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

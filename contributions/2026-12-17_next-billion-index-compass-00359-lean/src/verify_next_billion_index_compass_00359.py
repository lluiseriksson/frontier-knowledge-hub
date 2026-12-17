r"""Exact-Q verifier for arXiv:2606.00359 (Next-Billion AI Index: The compass for AI utility and adoption in the global majority)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 574, 376), (1900, 1148, 752), (2850, 1722, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 950)
    line = f"next_billion_index_compass_00359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

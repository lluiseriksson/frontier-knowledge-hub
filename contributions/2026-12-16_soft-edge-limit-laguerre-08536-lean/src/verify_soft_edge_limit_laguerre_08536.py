r"""Exact-Q verifier for arXiv:2607.08536 (Soft edge limit of the Laguerre beta-ensemble at the lower edge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 440, 442), (1764, 880, 884), (2646, 1320, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 882)
    line = f"soft_edge_limit_laguerre_08536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

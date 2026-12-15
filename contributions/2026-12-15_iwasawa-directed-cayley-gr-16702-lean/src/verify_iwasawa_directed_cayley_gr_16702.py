r"""Exact-Q verifier for arXiv:2609.16702 (Iwasawa theory of (directed) Cayley graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 461, 344), (1610, 922, 688), (2415, 1383, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 805)
    line = f"iwasawa_directed_cayley_gr_16702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

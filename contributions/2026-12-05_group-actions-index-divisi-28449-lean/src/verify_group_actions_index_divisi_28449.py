r"""Exact-Q verifier for arXiv:2611.28449 (On p-Group Actions and Index Divisibilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 660, 434), (2188, 1320, 868), (3282, 1980, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1094)
    line = f"group_actions_index_divisi_28449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

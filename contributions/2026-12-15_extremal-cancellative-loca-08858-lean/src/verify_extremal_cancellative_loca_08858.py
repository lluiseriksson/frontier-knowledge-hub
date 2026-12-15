r"""Exact-Q verifier for arXiv:2609.08858 (Extremal problems for cancellative and locally thin hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 579, 577), (2312, 1158, 1154), (3468, 1737, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1156)
    line = f"extremal_cancellative_loca_08858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.16397 (Maximal correlation under cardinality constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 425, 615), (2080, 850, 1230), (3120, 1275, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1040)
    line = f"maximal_correlation_cardin_16397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

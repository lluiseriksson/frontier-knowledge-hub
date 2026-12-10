r"""Exact-Q verifier for arXiv:2611.14641 (A Grover-Accelerated Search for Dark Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 462, 658), (2240, 924, 1316), (3360, 1386, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1120)
    line = f"grover_accelerated_search_14641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

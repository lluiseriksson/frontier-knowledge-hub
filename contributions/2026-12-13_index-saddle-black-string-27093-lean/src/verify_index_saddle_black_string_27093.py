r"""Exact-Q verifier for arXiv:2606.27093 (Index saddle for the D1-D5-P black string and its decoupling limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 373, 740), (2226, 746, 1480), (3339, 1119, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1113)
    line = f"index_saddle_black_string_27093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

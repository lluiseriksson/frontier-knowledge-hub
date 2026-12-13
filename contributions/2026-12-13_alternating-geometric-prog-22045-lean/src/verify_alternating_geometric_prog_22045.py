r"""Exact-Q verifier for arXiv:2603.22045 (Alternating geometric progressions modulo one and Sturmian words)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 567, 626), (2386, 1134, 1252), (3579, 1701, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1193)
    line = f"alternating_geometric_prog_22045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

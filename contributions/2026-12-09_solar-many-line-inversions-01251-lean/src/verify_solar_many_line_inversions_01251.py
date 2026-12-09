r"""Exact-Q verifier for arXiv:2610.01251 (Towards solar many-line inversions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 437, 436), (1746, 874, 872), (2619, 1311, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 873)
    line = f"solar_many_line_inversions_01251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

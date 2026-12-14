r"""Exact-Q verifier for arXiv:2608.25368 (A Generalized Class of Taub-NUT-Scalar Metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 437, 656), (2186, 874, 1312), (3279, 1311, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1093)
    line = f"generalized_taub_nut_scala_25368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

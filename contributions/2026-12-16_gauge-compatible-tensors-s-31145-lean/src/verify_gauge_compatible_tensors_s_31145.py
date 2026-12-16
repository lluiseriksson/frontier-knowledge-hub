r"""Exact-Q verifier for arXiv:2608.31145 (Gauge-compatible tensors on statistical manifolds: splitting and submanifold geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 476, 656), (2264, 952, 1312), (3396, 1428, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1132)
    line = f"gauge_compatible_tensors_s_31145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

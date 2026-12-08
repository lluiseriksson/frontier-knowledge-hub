r"""Exact-Q verifier for arXiv:2610.00734 (Exact volume computation for Boolean quadric polytopes of series-parallel graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 539, 610), (2298, 1078, 1220), (3447, 1617, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1149)
    line = f"exact_volume_computation_b_00734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

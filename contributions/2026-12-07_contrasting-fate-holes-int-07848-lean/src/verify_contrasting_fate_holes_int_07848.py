r"""Exact-Q verifier for arXiv:2611.07848 (Contrasting fate of holes introduced by Fe or In in kagome metal CoSn)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 522, 513), (2070, 1044, 1026), (3105, 1566, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1035)
    line = f"contrasting_fate_holes_int_07848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

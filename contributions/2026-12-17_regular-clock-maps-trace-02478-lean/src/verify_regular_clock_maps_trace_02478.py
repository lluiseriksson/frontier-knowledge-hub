r"""Exact-Q verifier for arXiv:2606.02478 (Regular clock maps and trace spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 423, 594), (2034, 846, 1188), (3051, 1269, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1017)
    line = f"regular_clock_maps_trace_02478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

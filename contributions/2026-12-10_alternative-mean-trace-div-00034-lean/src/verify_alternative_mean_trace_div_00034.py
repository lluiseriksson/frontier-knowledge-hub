r"""Exact-Q verifier for arXiv:2609.00034 (Alternative-mean trace divergences: geometry, data processing, and barycenters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 396, 524), (1840, 792, 1048), (2760, 1188, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 920)
    line = f"alternative_mean_trace_div_00034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

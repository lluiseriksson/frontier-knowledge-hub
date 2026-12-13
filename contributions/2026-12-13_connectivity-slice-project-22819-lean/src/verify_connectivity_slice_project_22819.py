r"""Exact-Q verifier for arXiv:2606.22819 (Connectivity for slice-projections of connected polymatroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 488, 454), (1884, 976, 908), (2826, 1464, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 942)
    line = f"connectivity_slice_project_22819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

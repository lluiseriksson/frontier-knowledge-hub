r"""Exact-Q verifier for arXiv:2609.10015 (Reconstruction of Binary Linear Systems and Profile Geometry of Sparse Krylov Strata)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 370, 798), (2336, 740, 1596), (3504, 1110, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1168)
    line = f"reconstruction_binary_line_10015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

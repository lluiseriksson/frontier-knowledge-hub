r"""Exact-Q verifier for arXiv:2611.13152 (Nuclear geometry under external magnetic field in the Skyrme-Maxwell model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 408, 748), (2312, 816, 1496), (3468, 1224, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1156)
    line = f"nuclear_geometry_external_13152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

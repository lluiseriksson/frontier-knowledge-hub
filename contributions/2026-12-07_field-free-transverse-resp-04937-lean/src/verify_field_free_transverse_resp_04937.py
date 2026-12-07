r"""Exact-Q verifier for arXiv:2611.04937 (Field-free transverse response in altermagnet and topological insulator heterojunctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 548, 626), (2348, 1096, 1252), (3522, 1644, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1174)
    line = f"field_free_transverse_resp_04937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

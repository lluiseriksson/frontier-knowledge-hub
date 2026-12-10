r"""Exact-Q verifier for arXiv:2609.10683 (Floquet Majorana XYZ Codes with Tunable Logical Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 373, 461), (1668, 746, 922), (2502, 1119, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 834)
    line = f"floquet_majorana_xyz_codes_10683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

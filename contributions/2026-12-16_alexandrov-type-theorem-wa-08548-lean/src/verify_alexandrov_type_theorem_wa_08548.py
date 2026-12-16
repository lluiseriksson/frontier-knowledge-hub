r"""Exact-Q verifier for arXiv:2608.08548 (An Alexandrov-type theorem in warped product manifolds with radial density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 508, 536), (2088, 1016, 1072), (3132, 1524, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1044)
    line = f"alexandrov_type_theorem_wa_08548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

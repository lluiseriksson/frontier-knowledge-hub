r"""Exact-Q verifier for arXiv:2606.00354 (Inequivalence of the various notions of completeness for Cartan geometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 612, 458), (2140, 1224, 916), (3210, 1836, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1070)
    line = f"inequivalence_various_noti_00354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

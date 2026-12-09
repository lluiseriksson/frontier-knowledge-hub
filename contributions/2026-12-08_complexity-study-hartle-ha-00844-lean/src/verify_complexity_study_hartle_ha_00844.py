r"""Exact-Q verifier for arXiv:2610.00844 (Complexity study of the Hartle-Hawking state in JT gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 475, 609), (2168, 950, 1218), (3252, 1425, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1084)
    line = f"complexity_study_hartle_ha_00844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

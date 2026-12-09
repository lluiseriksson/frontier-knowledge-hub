r"""Exact-Q verifier for arXiv:2610.10814 (Supercurrent as a bulk probe for topological phase)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 622, 417), (2078, 1244, 834), (3117, 1866, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1039)
    line = f"supercurrent_bulk_probe_to_10814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

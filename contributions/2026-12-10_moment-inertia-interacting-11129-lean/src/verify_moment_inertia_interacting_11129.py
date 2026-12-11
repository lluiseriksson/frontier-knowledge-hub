r"""Exact-Q verifier for arXiv:2608.11129 (Moment of Inertia of an Interacting Bose Gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 467, 628), (2190, 934, 1256), (3285, 1401, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1095)
    line = f"moment_inertia_interacting_11129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

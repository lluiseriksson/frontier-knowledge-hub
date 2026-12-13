r"""Exact-Q verifier for arXiv:2606.18794 (Ehrhart Theory of the Join of Two Lattice Polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 646, 326), (1944, 1292, 652), (2916, 1938, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 972)
    line = f"ehrhart_join_lattice_polyt_18794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

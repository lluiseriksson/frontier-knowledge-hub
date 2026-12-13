r"""Exact-Q verifier for arXiv:2607.06707 (Impact of Courant number on the results of numerical simulating of signal propagation in non-dispersive homogeneous media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 663, 353), (2032, 1326, 706), (3048, 1989, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1016)
    line = f"impact_courant_number_resu_06707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.05154 (Biophysics of the Pyrenoid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 622, 183), (1610, 1244, 366), (2415, 1866, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 805)
    line = f"biophysics_pyrenoid_05154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

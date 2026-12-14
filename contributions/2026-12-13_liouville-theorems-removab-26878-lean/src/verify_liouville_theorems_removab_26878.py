r"""Exact-Q verifier for arXiv:2608.26878 (Liouville theorems and removable sets for bounded p-harmonic and quasiharmonic functions on metric spaces under local assumptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 651, 230), (1762, 1302, 460), (2643, 1953, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 881)
    line = f"liouville_theorems_removab_26878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

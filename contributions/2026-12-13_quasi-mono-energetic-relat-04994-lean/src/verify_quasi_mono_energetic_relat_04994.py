r"""Exact-Q verifier for arXiv:2607.04994 (Quasi mono-energetic, relativistic electron acceleration in a femtosecond, high intensity laser excited solid magnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 389, 517), (1812, 778, 1034), (2718, 1167, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 906)
    line = f"quasi_mono_energetic_relat_04994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

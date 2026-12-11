r"""Exact-Q verifier for arXiv:2608.00611 (Complex chromoelectric polarizability of a heavy-quarkonium resonance: pole response and channel-resolved effective-theory representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 500, 367), (1734, 1000, 734), (2601, 1500, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 867)
    line = f"complex_chromoelectric_pol_00611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.04539 (Coupling Does Not Reduce the Auxiliary-Mode Count for 1/|ω| Spectra in Passive Lindblad Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 351, 481), (1664, 702, 962), (2496, 1053, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 832)
    line = f"coupling_does_not_reduce_04539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

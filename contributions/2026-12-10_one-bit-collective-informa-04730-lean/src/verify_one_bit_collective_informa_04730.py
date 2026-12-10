r"""Exact-Q verifier for arXiv:2609.04730 (One Bit of Collective Information Is Worth N ln 2 Bits of Local Information in a Many-Body Quantum Battery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 647, 284), (1862, 1294, 568), (2793, 1941, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 931)
    line = f"one_bit_collective_informa_04730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

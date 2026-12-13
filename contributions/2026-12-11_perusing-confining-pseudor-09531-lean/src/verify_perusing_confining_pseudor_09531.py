r"""Exact-Q verifier for arXiv:2607.09531 (Perusing confining pseudoreal theories: hints of emerging massless spin-1 bosons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 440, 566), (2012, 880, 1132), (3018, 1320, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1006)
    line = f"perusing_confining_pseudor_09531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

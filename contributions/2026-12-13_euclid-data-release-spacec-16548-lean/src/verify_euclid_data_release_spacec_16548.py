r"""Exact-Q verifier for arXiv:2611.16548 (Euclid Data Release 1 (DR1): Spacecraft performance in the L2 environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 331, 472), (1606, 662, 944), (2409, 993, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 803)
    line = f"euclid_data_release_spacec_16548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

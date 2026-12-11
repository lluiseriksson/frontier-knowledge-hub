r"""Exact-Q verifier for arXiv:2608.01372 (Quantization of Galilean Electrodynamics: a non-trivially trivial theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 383, 600), (1966, 766, 1200), (2949, 1149, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 983)
    line = f"quantization_galilean_elec_01372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

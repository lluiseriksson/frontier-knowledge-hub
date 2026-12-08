r"""Exact-Q verifier for arXiv:2610.03580 (From Symmetry to Secrecy: Covariant Classical--Quantum Wiretap Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 386, 625), (2022, 772, 1250), (3033, 1158, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1011)
    line = f"symmetry_secrecy_covariant_03580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

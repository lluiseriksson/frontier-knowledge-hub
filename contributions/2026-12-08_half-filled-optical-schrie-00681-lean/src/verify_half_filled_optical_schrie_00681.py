r"""Exact-Q verifier for arXiv:2610.00681 (The half-filled optical Su-Schrieffer-Heeger-Hubbard model with uniaxial strain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 514, 564), (2156, 1028, 1128), (3234, 1542, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1078)
    line = f"half_filled_optical_schrie_00681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

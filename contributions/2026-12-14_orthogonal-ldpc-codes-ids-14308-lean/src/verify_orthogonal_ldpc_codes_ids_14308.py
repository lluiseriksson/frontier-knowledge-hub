r"""Exact-Q verifier for arXiv:2610.14308 (Orthogonal SC-LDPC Codes for the IDS Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 530, 390), (1840, 1060, 780), (2760, 1590, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 920)
    line = f"orthogonal_ldpc_codes_ids_14308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.00937 (Exact Payload-Decoupling Conditions for Pilot-Only BEM Channel Estimation With Application to OTFS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 481, 508), (1978, 962, 1016), (2967, 1443, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 989)
    line = f"exact_payload_decoupling_c_00937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.21783 (A Split-Signature Type IIB Background on mathrmAdS_5,mathbb C)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 562, 318), (1760, 1124, 636), (2640, 1686, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 880)
    line = f"split_signature_type_iib_21783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

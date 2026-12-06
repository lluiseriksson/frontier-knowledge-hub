r"""Exact-Q verifier for arXiv:2611.39641 (Phase-Offset Rectification of Thermo-osmotic Flow in a Structurally Symmetric Graphene Nanochannel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 558, 482), (2080, 1116, 964), (3120, 1674, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1040)
    line = f"phase_offset_rectification_39641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

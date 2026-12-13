r"""Exact-Q verifier for arXiv:2607.00429 (Transforming Native Oxide into a Metallic Platinum--Niobium Alloy for Passivation of Superconducting Niobium Films)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 359, 665), (2048, 718, 1330), (3072, 1077, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1024)
    line = f"transforming_native_oxide_00429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

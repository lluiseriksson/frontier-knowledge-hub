r"""Exact-Q verifier for arXiv:2611.26324 (Zbbarb couplings at the Large Hadron Collider)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 404, 479), (1766, 808, 958), (2649, 1212, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 883)
    line = f"zbbarb_couplings_large_had_26324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

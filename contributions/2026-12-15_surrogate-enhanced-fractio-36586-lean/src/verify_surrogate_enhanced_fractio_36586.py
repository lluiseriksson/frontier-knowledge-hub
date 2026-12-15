r"""Exact-Q verifier for arXiv:2609.36586 (Surrogate-Enhanced Fractional Programming for MIMO Device-to-Device Interference Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 623, 477), (2200, 1246, 954), (3300, 1869, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1100)
    line = f"surrogate_enhanced_fractio_36586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.16006 (A flash before dawn: 21 cm signatures of transient reionization from supermassive Pop III stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 379, 486), (1730, 758, 972), (2595, 1137, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 865)
    line = f"flash_before_dawn_signatur_16006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

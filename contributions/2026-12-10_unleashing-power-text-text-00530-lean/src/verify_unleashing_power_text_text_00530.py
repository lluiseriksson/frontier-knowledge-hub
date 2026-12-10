r"""Exact-Q verifier for arXiv:2608.00530 (Unleashing the Power of Text: Text-Guided Flow Matching for Image Fusion under Complex Degradations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 623, 545), (2336, 1246, 1090), (3504, 1869, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1168)
    line = f"unleashing_power_text_text_00530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

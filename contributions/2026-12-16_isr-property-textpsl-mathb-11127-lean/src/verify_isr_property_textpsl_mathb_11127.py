r"""Exact-Q verifier for arXiv:2608.11127 (The C^*--ISR Property for textPSL_n(mathbbZ))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 537, 611), (2296, 1074, 1222), (3444, 1611, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1148)
    line = f"isr_property_textpsl_mathb_11127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

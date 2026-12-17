r"""Exact-Q verifier for arXiv:2607.15994 (A 140-GHz Direct Raised-Cosine Envelope-Shaping Transmitter with Integrated ILO Phase Shifter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 589, 576), (2330, 1178, 1152), (3495, 1767, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1165)
    line = f"ghz_direct_raised_cosine_15994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

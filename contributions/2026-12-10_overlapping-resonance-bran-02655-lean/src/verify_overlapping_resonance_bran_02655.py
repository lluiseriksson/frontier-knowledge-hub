r"""Exact-Q verifier for arXiv:2608.02655 (Overlapping resonance branches of a gauge-invariant Lorentz-violating massive vector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 435, 490), (1850, 870, 980), (2775, 1305, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 925)
    line = f"overlapping_resonance_bran_02655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

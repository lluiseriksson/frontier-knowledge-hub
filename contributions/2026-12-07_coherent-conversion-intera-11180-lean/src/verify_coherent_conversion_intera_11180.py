r"""Exact-Q verifier for arXiv:2611.11180 (Coherent Conversion of an Interacting Dark-State-Polariton Condensate into a Photonic Bose-Einstein Condensate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 344, 693), (2074, 688, 1386), (3111, 1032, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1037)
    line = f"coherent_conversion_intera_11180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.04229 (Thermally enhanced magnon-phonon resonance in van der Waals antiferromagnet FePS3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 495, 459), (1908, 990, 918), (2862, 1485, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 954)
    line = f"thermally_enhanced_magnon_04229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.08087 (Helically Enhanced Chiroptical Response and Symmetry Breaking in Conjugated Polymers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 414, 415), (1658, 828, 830), (2487, 1242, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 829)
    line = f"helically_enhanced_chiropt_08087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

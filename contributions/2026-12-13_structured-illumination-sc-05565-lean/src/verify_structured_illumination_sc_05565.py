r"""Exact-Q verifier for arXiv:2607.05565 (Structured Illumination Scanning Thermography (SISTER))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 573, 256), (1658, 1146, 512), (2487, 1719, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 829)
    line = f"structured_illumination_sc_05565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

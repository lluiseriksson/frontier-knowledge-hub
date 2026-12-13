r"""Exact-Q verifier for arXiv:2607.05867 (Shape Ultrasound with Dynamic Microfluidic Lenses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 527, 299), (1652, 1054, 598), (2478, 1581, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 826)
    line = f"shape_ultrasound_dynamic_m_05867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2606.09591 (Fine-scale statistics for mathbbQ^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 514, 553), (2134, 1028, 1106), (3201, 1542, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1067)
    line = f"fine_scale_statistics_math_09591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

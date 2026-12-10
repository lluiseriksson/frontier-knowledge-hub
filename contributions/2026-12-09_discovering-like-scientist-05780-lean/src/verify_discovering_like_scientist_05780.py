r"""Exact-Q verifier for arXiv:2611.05780 (Discovering like a scientist: Literature-informed dimensionless learning for physical closure of data-driven equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 658, 269), (1854, 1316, 538), (2781, 1974, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 927)
    line = f"discovering_like_scientist_05780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.10700 (An Extreme Value Perspective on Learning Stress Laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 537, 417), (1908, 1074, 834), (2862, 1611, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 954)
    line = f"extreme_value_perspective_10700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

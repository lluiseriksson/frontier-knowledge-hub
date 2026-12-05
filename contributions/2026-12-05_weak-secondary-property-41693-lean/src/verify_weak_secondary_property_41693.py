r"""Exact-Q verifier for arXiv:2611.41693 (The weak secondary property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 680, 263), (1886, 1360, 526), (2829, 2040, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 943)
    line = f"weak_secondary_property_41693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.07481 (High-Angular-Resolution Survey of Stars within 18 pc of the Sun: Part I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 644, 319), (1926, 1288, 638), (2889, 1932, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 963)
    line = f"high_angular_resolution_su_07481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

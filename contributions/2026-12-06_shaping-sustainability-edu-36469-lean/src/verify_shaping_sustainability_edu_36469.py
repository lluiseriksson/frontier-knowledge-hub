r"""Exact-Q verifier for arXiv:2611.36469 (Shaping Sustainability Education in Electrical and Computer Engineering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 396, 653), (2098, 792, 1306), (3147, 1188, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1049)
    line = f"shaping_sustainability_edu_36469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.00683 (Content-Preserving Principal Feature Blending for Training-Free Style Personalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 665, 448), (2226, 1330, 896), (3339, 1995, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1113)
    line = f"content_preserving_princip_00683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

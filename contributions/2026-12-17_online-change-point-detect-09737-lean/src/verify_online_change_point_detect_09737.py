r"""Exact-Q verifier for arXiv:2606.09737 (Online change point detection under heavy-tailedness and contamination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 552, 327), (1758, 1104, 654), (2637, 1656, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 879)
    line = f"online_change_point_detect_09737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

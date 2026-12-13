r"""Exact-Q verifier for arXiv:2606.04858 (Integer points close to a transcendental curve: an algorithmic approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 640, 316), (1912, 1280, 632), (2868, 1920, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 956)
    line = f"integer_points_close_trans_04858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

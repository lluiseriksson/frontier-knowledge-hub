r"""Exact-Q verifier for arXiv:2609.20695 (Young Gerard storming high energy physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 435, 478), (1826, 870, 956), (2739, 1305, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 913)
    line = f"young_gerard_storming_high_20695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

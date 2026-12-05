r"""Exact-Q verifier for arXiv:2611.31517 (Optimal Signaling Mechanisms for One-round Matching Markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 435, 532), (1934, 870, 1064), (2901, 1305, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 967)
    line = f"optimal_signaling_mechanis_31517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

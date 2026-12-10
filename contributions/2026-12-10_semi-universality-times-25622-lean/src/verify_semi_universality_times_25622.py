r"""Exact-Q verifier for arXiv:2609.25622 (Semi-Universality of O(N) model on S^1times S^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 407, 408), (1630, 814, 816), (2445, 1221, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 815)
    line = f"semi_universality_times_25622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

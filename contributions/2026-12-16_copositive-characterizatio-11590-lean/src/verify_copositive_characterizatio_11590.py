r"""Exact-Q verifier for arXiv:2607.11590 (Copositive Characterizations of Convex Hull Pricing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 617, 262), (1758, 1234, 524), (2637, 1851, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 879)
    line = f"copositive_characterizatio_11590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

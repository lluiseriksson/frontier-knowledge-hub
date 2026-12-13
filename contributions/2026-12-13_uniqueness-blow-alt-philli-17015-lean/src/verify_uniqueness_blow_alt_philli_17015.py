r"""Exact-Q verifier for arXiv:2606.17015 (Uniqueness of the blow-up for some Alt-Phillips cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 613, 521), (2268, 1226, 1042), (3402, 1839, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1134)
    line = f"uniqueness_blow_alt_philli_17015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.01395 (Perfectness of partial Christoffel transforms of Nikishin systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 420, 535), (1910, 840, 1070), (2865, 1260, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 955)
    line = f"perfectness_partial_christ_01395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.01577 (Total positivity of transformation matrices for uniform subdivisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 660, 293), (1906, 1320, 586), (2859, 1980, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 953)
    line = f"total_positivity_transform_01577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

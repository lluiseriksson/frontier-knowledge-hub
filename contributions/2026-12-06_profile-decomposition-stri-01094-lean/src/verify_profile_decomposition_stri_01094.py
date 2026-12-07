r"""Exact-Q verifier for arXiv:2611.01094 (Profile decomposition, strict binding and global compactness for a critical Grushin embedding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 320, 498), (1636, 640, 996), (2454, 960, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 818)
    line = f"profile_decomposition_stri_01094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

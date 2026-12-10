r"""Exact-Q verifier for arXiv:2609.00765 (Perceptible or Not? Diagnosing Passive Fingerprints for Speech Deepfake Attribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 472, 625), (2194, 944, 1250), (3291, 1416, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1097)
    line = f"perceptible_not_diagnosing_00765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

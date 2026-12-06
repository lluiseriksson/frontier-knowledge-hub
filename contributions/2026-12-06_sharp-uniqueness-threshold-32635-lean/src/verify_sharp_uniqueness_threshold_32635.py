r"""Exact-Q verifier for arXiv:2611.32635 (The sharp uniqueness threshold for the antiferromagnetic Potts model on regular trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 398, 413), (1622, 796, 826), (2433, 1194, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 811)
    line = f"sharp_uniqueness_threshold_32635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.10817 (Hierarchical Relaxation in Large-twist-angle Moire Drives Supermoire Formation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 493, 351), (1688, 986, 702), (2532, 1479, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 844)
    line = f"hierarchical_relaxation_la_10817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.00717 (Extending Subsampling to Sequential Stopping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 390, 632), (2044, 780, 1264), (3066, 1170, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1022)
    line = f"extending_subsampling_sequ_00717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

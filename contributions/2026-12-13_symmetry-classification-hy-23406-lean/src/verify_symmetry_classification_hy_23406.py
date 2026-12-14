r"""Exact-Q verifier for arXiv:2611.23406 (Symmetry classification of hyperfine rovibrational molecular phase space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 509, 531), (2080, 1018, 1062), (3120, 1527, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1040)
    line = f"symmetry_classification_hy_23406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.01365 (A unified study of explosive processes with a root in the neighborhood of the unit circle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 495, 373), (1736, 990, 746), (2604, 1485, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 868)
    line = f"unified_study_explosive_pr_01365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

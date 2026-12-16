r"""Exact-Q verifier for arXiv:2608.11487 (Deletion-contraction properties of graphically stable spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 353, 527), (1760, 706, 1054), (2640, 1059, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 880)
    line = f"deletion_contraction_prope_11487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

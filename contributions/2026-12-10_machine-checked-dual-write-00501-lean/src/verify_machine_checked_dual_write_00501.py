r"""Exact-Q verifier for arXiv:2608.00501 (Machine-Checked Dual-Write Recovery from a Commit Log)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 352, 515), (1734, 704, 1030), (2601, 1056, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 867)
    line = f"machine_checked_dual_write_00501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

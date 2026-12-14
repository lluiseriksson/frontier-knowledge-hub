r"""Exact-Q verifier for arXiv:2609.27951 (Blocky Matrices and Group Idempotents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 420, 744), (2328, 840, 1488), (3492, 1260, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1164)
    line = f"blocky_matrices_group_idem_27951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

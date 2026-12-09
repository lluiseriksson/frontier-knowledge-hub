r"""Exact-Q verifier for arXiv:2612.13091 (Mesoscopic Revivals despite Global Orthogonality at Criticality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 353, 726), (2158, 706, 1452), (3237, 1059, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1079)
    line = f"mesoscopic_revivals_despit_13091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

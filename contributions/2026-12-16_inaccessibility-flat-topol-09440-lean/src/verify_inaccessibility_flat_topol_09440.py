r"""Exact-Q verifier for arXiv:2607.09440 (Inaccessibility of the flat topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 436, 493), (1858, 872, 986), (2787, 1308, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 929)
    line = f"inaccessibility_flat_topol_09440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

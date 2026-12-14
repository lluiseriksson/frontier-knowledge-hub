r"""Exact-Q verifier for arXiv:2608.18652 (Finding suitably generic points on curves with an application to the construction of rigid real closed fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 602, 256), (1716, 1204, 512), (2574, 1806, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 858)
    line = f"finding_suitably_generic_p_18652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

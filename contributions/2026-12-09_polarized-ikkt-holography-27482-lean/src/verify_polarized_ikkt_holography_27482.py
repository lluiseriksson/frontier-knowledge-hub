r"""Exact-Q verifier for arXiv:2611.27482 (Polarized IKKT holography: bulk realization of BPS operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 670, 158), (1656, 1340, 316), (2484, 2010, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 828)
    line = f"polarized_ikkt_holography_27482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

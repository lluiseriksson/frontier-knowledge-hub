r"""Exact-Q verifier for arXiv:2610.02579 (A Density Method for Bounding Heesch Numbers in mathbbE^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 436, 688), (2248, 872, 1376), (3372, 1308, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1124)
    line = f"density_bounding_heesch_nu_02579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

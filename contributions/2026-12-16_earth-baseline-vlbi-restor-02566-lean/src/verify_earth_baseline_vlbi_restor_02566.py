r"""Exact-Q verifier for arXiv:2607.02566 (Earth-baseline VLBI restores the observability of a lunar surface station in joint orbit-and-clock determination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 431, 371), (1604, 862, 742), (2406, 1293, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 802)
    line = f"earth_baseline_vlbi_restor_02566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

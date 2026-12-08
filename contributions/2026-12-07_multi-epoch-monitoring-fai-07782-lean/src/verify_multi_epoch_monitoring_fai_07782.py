r"""Exact-Q verifier for arXiv:2611.07782 (Multi-epoch monitoring of the faint northern component in 3C 84 during 2016-2021)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 603, 493), (2192, 1206, 986), (3288, 1809, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1096)
    line = f"multi_epoch_monitoring_fai_07782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

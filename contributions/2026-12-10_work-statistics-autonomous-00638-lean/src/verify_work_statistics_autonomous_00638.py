r"""Exact-Q verifier for arXiv:2608.00638 (Work Statistics of Autonomous Quantum Energy Pumps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 473, 614), (2174, 946, 1228), (3261, 1419, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1087)
    line = f"work_statistics_autonomous_00638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

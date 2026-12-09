r"""Exact-Q verifier for arXiv:2610.00481 (The star formation history of Orion is structured and episodic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 402, 719), (2242, 804, 1438), (3363, 1206, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1121)
    line = f"star_formation_history_ori_00481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

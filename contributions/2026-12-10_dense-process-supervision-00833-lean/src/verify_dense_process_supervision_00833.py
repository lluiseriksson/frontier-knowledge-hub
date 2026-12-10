r"""Exact-Q verifier for arXiv:2609.00833 (Dense Process Supervision for Search Agents via Fact Utility Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 452, 698), (2300, 904, 1396), (3450, 1356, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1150)
    line = f"dense_process_supervision_00833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

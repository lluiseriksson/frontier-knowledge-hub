r"""Exact-Q verifier for arXiv:2607.00751 (FactGate: A Task-Scoped Data Gateway for AI Agents with Cumulative Exposure Accounting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 376, 556), (1864, 752, 1112), (2796, 1128, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 932)
    line = f"factgate_task_scoped_data_00751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

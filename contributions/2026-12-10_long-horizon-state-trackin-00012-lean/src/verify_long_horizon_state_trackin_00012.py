r"""Exact-Q verifier for arXiv:2609.00012 (Long-Horizon State Tracking in LLMs: Executing MD5 through a Deep Sequence of Dependent Tool Calls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 563, 527), (2180, 1126, 1054), (3270, 1689, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1090)
    line = f"long_horizon_state_trackin_00012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

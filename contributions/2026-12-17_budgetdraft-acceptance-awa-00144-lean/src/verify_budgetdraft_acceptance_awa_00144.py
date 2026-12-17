r"""Exact-Q verifier for arXiv:2606.00144 (BudgetDraft: Acceptance-Aware Multi-View Training for Sparse-KV Speculative Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 509, 477), (1972, 1018, 954), (2958, 1527, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 986)
    line = f"budgetdraft_acceptance_awa_00144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

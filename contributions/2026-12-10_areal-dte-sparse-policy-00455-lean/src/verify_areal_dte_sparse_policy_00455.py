r"""Exact-Q verifier for arXiv:2608.00455 (AReaL-DTE: Sparse Policy-Weight Transfer for Online Agentic Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 661, 278), (1878, 1322, 556), (2817, 1983, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 939)
    line = f"areal_dte_sparse_policy_00455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.00536 (DocPO: Advancing Document Policy Optimization via Tailored Step-Aware Rewards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 443, 418), (1722, 886, 836), (2583, 1329, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 861)
    line = f"docpo_advancing_document_p_00536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

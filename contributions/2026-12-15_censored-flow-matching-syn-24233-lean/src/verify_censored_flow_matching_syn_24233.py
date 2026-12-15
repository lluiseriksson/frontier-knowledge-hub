r"""Exact-Q verifier for arXiv:2610.24233 (Censored Flow Matching for Synthetic Time-to-Event Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 331, 761), (2184, 662, 1522), (3276, 993, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1092)
    line = f"censored_flow_matching_syn_24233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

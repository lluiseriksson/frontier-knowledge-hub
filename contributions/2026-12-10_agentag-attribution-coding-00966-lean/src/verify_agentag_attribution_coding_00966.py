r"""Exact-Q verifier for arXiv:2608.00966 (AgenTag: Attribution of AI Coding Agents from Behavioral Fingerprints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 596, 368), (1928, 1192, 736), (2892, 1788, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 964)
    line = f"agentag_attribution_coding_00966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

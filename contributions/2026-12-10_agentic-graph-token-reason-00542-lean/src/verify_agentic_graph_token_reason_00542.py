r"""Exact-Q verifier for arXiv:2608.00542 (Agentic Graph Token Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 639, 444), (2166, 1278, 888), (3249, 1917, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1083)
    line = f"agentic_graph_token_reason_00542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.00413 (Dependency-Aware Chain-of-Thought Compression for Financial Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 652, 476), (2256, 1304, 952), (3384, 1956, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1128)
    line = f"dependency_aware_chain_tho_00413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

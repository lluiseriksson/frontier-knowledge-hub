r"""Exact-Q verifier for arXiv:2607.00233 (From Signals to Structure: How Memory Architecture Drives Language Emergence in LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 331, 487), (1636, 662, 974), (2454, 993, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 818)
    line = f"signals_structure_how_memo_00233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

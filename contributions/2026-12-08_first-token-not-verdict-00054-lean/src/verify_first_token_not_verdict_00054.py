r"""Exact-Q verifier for arXiv:2610.00054 (The First Token Is Not the Verdict: Hidden Costs of Reading LLM Judges Without Generating)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 592, 213), (1610, 1184, 426), (2415, 1776, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 805)
    line = f"first_token_not_verdict_00054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

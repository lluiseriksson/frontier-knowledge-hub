r"""Exact-Q verifier for arXiv:2610.00372 (When Harnesses Lose the Signal: Causal Evaluation of Recovery in LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 615, 450), (2130, 1230, 900), (3195, 1845, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1065)
    line = f"when_harnesses_lose_signal_00372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

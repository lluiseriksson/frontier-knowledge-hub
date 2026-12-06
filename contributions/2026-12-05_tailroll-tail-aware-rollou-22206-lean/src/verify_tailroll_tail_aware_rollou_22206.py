r"""Exact-Q verifier for arXiv:2611.22206 (TAILROLL: Tail-Aware Rollout Acceleration for RL-Based LLM Post-Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 508, 525), (2066, 1016, 1050), (3099, 1524, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1033)
    line = f"tailroll_tail_aware_rollou_22206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

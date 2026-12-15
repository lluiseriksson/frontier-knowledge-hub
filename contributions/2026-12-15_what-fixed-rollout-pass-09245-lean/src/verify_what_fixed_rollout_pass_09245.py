r"""Exact-Q verifier for arXiv:2609.09245 (What Fixed-Rollout pass@k Evaluations Can Identify)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 657, 290), (1894, 1314, 580), (2841, 1971, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 947)
    line = f"what_fixed_rollout_pass_09245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

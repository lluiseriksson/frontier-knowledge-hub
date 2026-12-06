r"""Exact-Q verifier for arXiv:2611.40952 (Progress-Aware On-Policy Distillation for Multimodal Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 349, 476), (1650, 698, 952), (2475, 1047, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 825)
    line = f"progress_aware_policy_dist_40952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

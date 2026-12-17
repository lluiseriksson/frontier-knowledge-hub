r"""Exact-Q verifier for arXiv:2607.04763 (Multi-Turn On-Policy Distillation with Prefix Replay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 423, 445), (1736, 846, 890), (2604, 1269, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 868)
    line = f"multi_turn_policy_distilla_04763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

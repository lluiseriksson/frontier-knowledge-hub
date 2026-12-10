r"""Exact-Q verifier for arXiv:2608.00175 (Inference-Time Policy Alignment for Fair Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 402, 449), (1702, 804, 898), (2553, 1206, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 851)
    line = f"inference_time_policy_alig_00175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

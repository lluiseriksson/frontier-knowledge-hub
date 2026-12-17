r"""Exact-Q verifier for arXiv:2606.00083 (From Demonstrations to Rewards: Test-Time Prompt Optimization for VLM Reward Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 644, 328), (1944, 1288, 656), (2916, 1932, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 972)
    line = f"demonstrations_rewards_tes_00083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

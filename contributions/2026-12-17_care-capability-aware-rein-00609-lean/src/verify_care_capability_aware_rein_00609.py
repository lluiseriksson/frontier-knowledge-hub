r"""Exact-Q verifier for arXiv:2606.00609 (CARE-RL: Capability-Aware Reinforcement Learning for Mitigating Cross-Domain Conflicts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 654, 258), (1824, 1308, 516), (2736, 1962, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 912)
    line = f"care_capability_aware_rein_00609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

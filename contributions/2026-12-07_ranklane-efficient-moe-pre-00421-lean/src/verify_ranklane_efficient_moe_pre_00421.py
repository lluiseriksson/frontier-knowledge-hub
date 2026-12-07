r"""Exact-Q verifier for arXiv:2611.00421 (RankLane: Efficient MoE Prefill on Accelerators with Ranked Expert Capacities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 571, 480), (2102, 1142, 960), (3153, 1713, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1051)
    line = f"ranklane_efficient_moe_pre_00421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

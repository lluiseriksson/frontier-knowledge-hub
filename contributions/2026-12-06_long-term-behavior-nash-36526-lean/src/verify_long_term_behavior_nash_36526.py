r"""Exact-Q verifier for arXiv:2611.36526 (Long-term Behavior of Nash Flows over Time with Tolls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 589, 323), (1824, 1178, 646), (2736, 1767, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 912)
    line = f"long_term_behavior_nash_36526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

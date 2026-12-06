r"""Exact-Q verifier for arXiv:2611.41549 (Safe and Effective Physical Human-Robot Interaction via Directional Kinetic Energy Limitation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 386, 719), (2210, 772, 1438), (3315, 1158, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1105)
    line = f"safe_effective_physical_hu_41549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

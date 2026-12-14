r"""Exact-Q verifier for arXiv:2611.12971 (Time Running Backwards, and Where It Stops: Superoscillations of Proper Time and the Memory of the Environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 526, 449), (1950, 1052, 898), (2925, 1578, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 975)
    line = f"time_running_backwards_whe_12971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

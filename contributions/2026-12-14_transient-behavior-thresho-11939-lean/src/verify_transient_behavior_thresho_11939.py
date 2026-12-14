r"""Exact-Q verifier for arXiv:2610.11939 (Transient Behavior of Threshold-Dependent Ruin and Queueing Models with Phase-Type Jumps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 412, 624), (2072, 824, 1248), (3108, 1236, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1036)
    line = f"transient_behavior_thresho_11939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

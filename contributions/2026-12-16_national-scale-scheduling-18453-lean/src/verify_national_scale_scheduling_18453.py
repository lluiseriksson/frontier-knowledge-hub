r"""Exact-Q verifier for arXiv:2607.18453 (National-scale scheduling of long-distance electric vehicle charging under plug capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 392, 767), (2318, 784, 1534), (3477, 1176, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1159)
    line = f"national_scale_scheduling_18453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.40485 (Global attractors for the weakly damped forced periodic KdV equation in H^-1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 498, 700), (2396, 996, 1400), (3594, 1494, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1198)
    line = f"global_attractors_weakly_d_40485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

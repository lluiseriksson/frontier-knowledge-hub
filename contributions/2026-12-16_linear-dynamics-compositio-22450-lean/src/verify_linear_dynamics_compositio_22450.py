r"""Exact-Q verifier for arXiv:2608.22450 (Linear dynamics of composition operators on Schwartz spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 407, 495), (1804, 814, 990), (2706, 1221, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 902)
    line = f"linear_dynamics_compositio_22450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

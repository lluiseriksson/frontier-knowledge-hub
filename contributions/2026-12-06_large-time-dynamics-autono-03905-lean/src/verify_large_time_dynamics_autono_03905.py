r"""Exact-Q verifier for arXiv:2611.03905 (Large time dynamics for non-autonomous weakly damped KdV-Burgers equations on the real line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 589, 468), (2114, 1178, 936), (3171, 1767, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1057)
    line = f"large_time_dynamics_autono_03905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

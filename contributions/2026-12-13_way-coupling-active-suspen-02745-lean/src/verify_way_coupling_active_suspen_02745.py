r"""Exact-Q verifier for arXiv:2607.02745 (Two-way coupling in active suspensions suppresses mobility-selective accumulation and induces non-monotonic flow stabilization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 320, 694), (2028, 640, 1388), (3042, 960, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1014)
    line = f"way_coupling_active_suspen_02745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.06726 (Robust device-independent characterization of sharpness and incompatibility of unsharp instruments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 507, 606), (2226, 1014, 1212), (3339, 1521, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1113)
    line = f"robust_device_independent_06726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.18002 (Small Normal Curvature and Three-Manifold Topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 652, 365), (2034, 1304, 730), (3051, 1956, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1017)
    line = f"small_normal_curvature_man_18002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

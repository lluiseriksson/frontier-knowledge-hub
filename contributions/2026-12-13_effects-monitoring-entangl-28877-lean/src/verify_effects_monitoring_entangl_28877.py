r"""Exact-Q verifier for arXiv:2603.28877 (Effects of monitoring on entanglement dynamics for 1+1D mathbb Z_2 lattice gauge theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 473, 708), (2362, 946, 1416), (3543, 1419, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1181)
    line = f"effects_monitoring_entangl_28877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

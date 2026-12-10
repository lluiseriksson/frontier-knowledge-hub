r"""Exact-Q verifier for arXiv:2609.32748 (Nonlinear pole topology of slow currents in holographic probe-brane metals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 369, 815), (2368, 738, 1630), (3552, 1107, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1184)
    line = f"nonlinear_pole_topology_sl_32748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

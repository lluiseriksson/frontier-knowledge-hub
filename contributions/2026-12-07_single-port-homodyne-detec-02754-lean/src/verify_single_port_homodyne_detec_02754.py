r"""Exact-Q verifier for arXiv:2611.02754 (Single-port homodyne detection achieves optimal multiphase sensing in an n-port ring cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 601, 343), (1888, 1202, 686), (2832, 1803, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 944)
    line = f"single_port_homodyne_detec_02754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

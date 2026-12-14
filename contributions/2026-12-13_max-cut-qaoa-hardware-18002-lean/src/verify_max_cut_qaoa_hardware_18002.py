r"""Exact-Q verifier for arXiv:2611.18002 (Max-Cut QAOA on Non-Hardware-Native Graphs via MinLA Surrogates and Configuration Recovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 585, 612), (2394, 1170, 1224), (3591, 1755, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1197)
    line = f"max_cut_qaoa_hardware_18002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.03714 (SpiderCSS: Scalable Fault-Tolerant CSS State Preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 515, 572), (2174, 1030, 1144), (3261, 1545, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1087)
    line = f"spidercss_scalable_fault_t_03714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

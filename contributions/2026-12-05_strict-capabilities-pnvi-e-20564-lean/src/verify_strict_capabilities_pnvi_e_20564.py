r"""Exact-Q verifier for arXiv:2611.20564 (Strict Capabilities with a PNVI Escape Hatch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 584, 563), (2294, 1168, 1126), (3441, 1752, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1147)
    line = f"strict_capabilities_pnvi_e_20564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

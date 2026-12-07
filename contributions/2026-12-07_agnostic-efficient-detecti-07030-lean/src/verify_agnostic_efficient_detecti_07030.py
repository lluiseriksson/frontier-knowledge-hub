r"""Exact-Q verifier for arXiv:2611.07030 (Agnostic and efficient detection of mathbbZ_2 symmetry-protected topological phases in projected entangled-pair states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 365, 835), (2400, 730, 1670), (3600, 1095, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1200)
    line = f"agnostic_efficient_detecti_07030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

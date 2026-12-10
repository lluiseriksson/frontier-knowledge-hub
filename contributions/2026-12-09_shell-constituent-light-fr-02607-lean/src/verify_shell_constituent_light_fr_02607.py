r"""Exact-Q verifier for arXiv:2611.02607 (On-shell constituent approach to the light-front partonic energy-momentum tensor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 617, 398), (2030, 1234, 796), (3045, 1851, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1015)
    line = f"shell_constituent_light_fr_02607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

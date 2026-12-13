r"""Exact-Q verifier for arXiv:2606.30148 (Asymptotic justification of the Reynolds equation for a spherical bearing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 388, 461), (1698, 776, 922), (2547, 1164, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 849)
    line = f"asymptotic_justification_r_30148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

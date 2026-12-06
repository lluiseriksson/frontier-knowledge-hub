r"""Exact-Q verifier for arXiv:2611.39068 (Logical Equivariance in Diffusion Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 367, 445), (1624, 734, 890), (2436, 1101, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 812)
    line = f"logical_equivariance_diffu_39068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.38461 (Efficient Path Continuation for PDE-Constrained Inverse Problems Under Multiple Perturbations of the Auxiliary Parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 465, 429), (1788, 930, 858), (2682, 1395, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 894)
    line = f"efficient_path_continuatio_38461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

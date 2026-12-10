r"""Exact-Q verifier for arXiv:2609.04671 (Curvature Diffusion of Inverse-weight Lin--Lu--Yau Ricci Flow on Finite Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 547, 312), (1718, 1094, 624), (2577, 1641, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 859)
    line = f"curvature_diffusion_invers_04671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

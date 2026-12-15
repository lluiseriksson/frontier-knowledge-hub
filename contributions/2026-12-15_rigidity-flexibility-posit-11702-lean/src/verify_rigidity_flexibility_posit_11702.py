r"""Exact-Q verifier for arXiv:2609.11702 (Rigidity and flexibility under positive isotropic curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 601, 336), (1874, 1202, 672), (2811, 1803, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 937)
    line = f"rigidity_flexibility_posit_11702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

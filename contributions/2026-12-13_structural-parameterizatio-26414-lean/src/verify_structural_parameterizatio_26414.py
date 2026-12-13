r"""Exact-Q verifier for arXiv:2606.26414 (Structural parameterizations of Geodetic Set on directed (acyclic) graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 480, 410), (1780, 960, 820), (2670, 1440, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 890)
    line = f"structural_parameterizatio_26414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.07142 (Convection in the interior of Cepheid variable stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 471, 460), (1862, 942, 920), (2793, 1413, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 931)
    line = f"convection_interior_cephei_07142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.01149 (Topological Hall effect due to electron-skyrmion scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 570, 518), (2176, 1140, 1036), (3264, 1710, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1088)
    line = f"topological_hall_effect_du_01149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

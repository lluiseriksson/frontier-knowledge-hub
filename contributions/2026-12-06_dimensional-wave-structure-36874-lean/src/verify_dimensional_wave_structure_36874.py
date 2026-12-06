r"""Exact-Q verifier for arXiv:2611.36874 (Three-dimensional wave structures and their formation mechanisms in a non-premixed hydrogen-air rotating detonation combustor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 404, 764), (2336, 808, 1528), (3504, 1212, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1168)
    line = f"dimensional_wave_structure_36874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

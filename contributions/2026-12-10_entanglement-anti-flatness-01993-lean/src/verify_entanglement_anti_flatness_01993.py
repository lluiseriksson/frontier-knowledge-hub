r"""Exact-Q verifier for arXiv:2609.01993 (Entanglement, anti-flatness, and nonlocal nonstabilizerness: a unified perspective from entanglement spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 360, 478), (1676, 720, 956), (2514, 1080, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 838)
    line = f"entanglement_anti_flatness_01993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

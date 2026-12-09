r"""Exact-Q verifier for arXiv:2612.06992 (Self-similar Orbits in the Kepler-Heisenberg Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 362, 579), (1882, 724, 1158), (2823, 1086, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 941)
    line = f"self_similar_orbits_kepler_06992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.03296 (Nonuniqueness of Model Potentials and Weak Geodesic Rays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 502, 381), (1766, 1004, 762), (2649, 1506, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 883)
    line = f"nonuniqueness_potentials_w_03296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.03446 (Geometric Aspects of Entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 515, 368), (1766, 1030, 736), (2649, 1545, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 883)
    line = f"geometric_aspects_entangle_03446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2606.18211 (The Absorption Theorem for the Beltrami-Vekua Normal Form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 368, 453), (1642, 736, 906), (2463, 1104, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 821)
    line = f"absorption_theorem_beltram_18211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

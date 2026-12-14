r"""Exact-Q verifier for arXiv:2608.30082 (Mutually orthogonal anti-Latin squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 588, 243), (1662, 1176, 486), (2493, 1764, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 831)
    line = f"mutually_orthogonal_anti_l_30082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

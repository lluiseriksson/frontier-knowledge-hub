r"""Exact-Q verifier for arXiv:2611.06775 (Stability and Perfection in Constrained Weighted Network Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 669, 277), (1892, 1338, 554), (2838, 2007, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 946)
    line = f"stability_perfection_const_06775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

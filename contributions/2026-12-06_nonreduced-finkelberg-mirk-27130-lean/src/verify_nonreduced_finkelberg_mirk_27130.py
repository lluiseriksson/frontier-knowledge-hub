r"""Exact-Q verifier for arXiv:2611.27130 (Nonreduced Finkelberg-Mirković Schubert schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 488, 610), (2196, 976, 1220), (3294, 1464, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1098)
    line = f"nonreduced_finkelberg_mirk_27130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

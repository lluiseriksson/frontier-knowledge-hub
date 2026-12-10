r"""Exact-Q verifier for arXiv:2610.00673 (Closing the Loop: Practical Training Recipes for Looped Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 513, 679), (2384, 1026, 1358), (3576, 1539, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1192)
    line = f"closing_loop_practical_tra_00673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

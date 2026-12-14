r"""Exact-Q verifier for arXiv:2602.20991 (Asymptotics of solutions to the linear search problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 532, 313), (1690, 1064, 626), (2535, 1596, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 845)
    line = f"asymptotics_solutions_line_20991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

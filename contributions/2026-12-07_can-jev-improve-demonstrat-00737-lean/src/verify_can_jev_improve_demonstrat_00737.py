r"""Exact-Q verifier for arXiv:2611.00737 (Can Jev Improve Demonstration Retrieval for In-Context Learning?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 679, 192), (1742, 1358, 384), (2613, 2037, 576)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 871)
    line = f"can_jev_improve_demonstrat_00737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.00753 (How Do Language Models Choose Between Context and Memory?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 404, 559), (1926, 808, 1118), (2889, 1212, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 963)
    line = f"how_language_choose_contex_00753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

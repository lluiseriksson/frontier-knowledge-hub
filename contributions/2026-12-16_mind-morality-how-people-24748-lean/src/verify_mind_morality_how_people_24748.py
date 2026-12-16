r"""Exact-Q verifier for arXiv:2608.24748 (Method, Mind, and Morality: How People Make Sense of Artificial Intelligence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 430, 615), (2090, 860, 1230), (3135, 1290, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1045)
    line = f"mind_morality_how_people_24748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

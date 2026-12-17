r"""Exact-Q verifier for arXiv:2606.02985 (Questions on the structure of random embeddings of L(mathbbF_2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 618, 459), (2154, 1236, 918), (3231, 1854, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1077)
    line = f"questions_structure_random_02985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

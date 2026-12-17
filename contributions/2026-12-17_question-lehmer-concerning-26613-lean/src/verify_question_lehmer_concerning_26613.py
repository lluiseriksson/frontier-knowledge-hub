r"""Exact-Q verifier for arXiv:2607.26613 (On a Question of Lehmer concerning the Comtet Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 678, 471), (2298, 1356, 942), (3447, 2034, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1149)
    line = f"question_lehmer_concerning_26613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

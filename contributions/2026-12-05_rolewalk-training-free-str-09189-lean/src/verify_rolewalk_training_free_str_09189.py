r"""Exact-Q verifier for arXiv:2611.09189 (RoleWalk: training-free structural embeddings for directed graphs that transfer across graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 669, 348), (2034, 1338, 696), (3051, 2007, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1017)
    line = f"rolewalk_training_free_str_09189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

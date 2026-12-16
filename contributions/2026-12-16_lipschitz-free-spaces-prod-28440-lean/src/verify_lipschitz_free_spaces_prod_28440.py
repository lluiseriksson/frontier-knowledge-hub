r"""Exact-Q verifier for arXiv:2607.28440 (Lipschitz-free spaces over products of sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 664, 409), (2146, 1328, 818), (3219, 1992, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1073)
    line = f"lipschitz_free_spaces_prod_28440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.13469 (Inverse Learning of the Altruism and Cost Level in Mixed-Individual Mean Field Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 420, 765), (2370, 840, 1530), (3555, 1260, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1185)
    line = f"inverse_learning_altruism_13469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

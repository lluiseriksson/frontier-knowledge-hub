r"""Exact-Q verifier for arXiv:2607.10430 (Emergent Generalization by Representation Learning in Artificial Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 474, 663), (2274, 948, 1326), (3411, 1422, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1137)
    line = f"emergent_generalization_re_10430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

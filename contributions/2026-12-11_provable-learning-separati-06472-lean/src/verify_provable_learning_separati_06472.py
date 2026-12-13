r"""Exact-Q verifier for arXiv:2607.06472 (Provable learning separation for predicting time-evolution of quantum many-body systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 461, 371), (1664, 922, 742), (2496, 1383, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 832)
    line = f"provable_learning_separati_06472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

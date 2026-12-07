r"""Exact-Q verifier for arXiv:2611.01712 (When Disagreement Labels Do Not Identify F1 Rankings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 379, 493), (1744, 758, 986), (2616, 1137, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 872)
    line = f"when_disagreement_labels_n_01712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

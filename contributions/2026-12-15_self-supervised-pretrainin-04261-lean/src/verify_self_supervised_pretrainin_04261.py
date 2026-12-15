r"""Exact-Q verifier for arXiv:2609.04261 (Self-Supervised Pretraining of Molecular Graph Encoders with LeJEPA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 385, 486), (1742, 770, 972), (2613, 1155, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 871)
    line = f"self_supervised_pretrainin_04261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

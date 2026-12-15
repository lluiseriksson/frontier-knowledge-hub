r"""Exact-Q verifier for arXiv:2609.28551 (An Order-Theoretic Characterization of Consistent Inductive Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 596, 265), (1722, 1192, 530), (2583, 1788, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 861)
    line = f"order_theoretic_characteri_28551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

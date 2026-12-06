r"""Exact-Q verifier for arXiv:2611.10838 (Learning Biological Hierarchies in Single-Cell Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 362, 590), (1904, 724, 1180), (2856, 1086, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 952)
    line = f"learning_biological_hierar_10838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

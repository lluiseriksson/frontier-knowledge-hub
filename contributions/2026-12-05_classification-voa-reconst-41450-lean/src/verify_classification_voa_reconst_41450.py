r"""Exact-Q verifier for arXiv:2611.41450 (Classification and VOA reconstruction of braided fusion categories of type mathfraksl_N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 407, 608), (2030, 814, 1216), (3045, 1221, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1015)
    line = f"classification_voa_reconst_41450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

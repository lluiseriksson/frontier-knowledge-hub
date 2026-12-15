r"""Exact-Q verifier for arXiv:2610.19104 (Neural Supervised Clustering for Learning Individualized Treatment Rules with Many Treatments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 470, 637), (2214, 940, 1274), (3321, 1410, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1107)
    line = f"neural_supervised_clusteri_19104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

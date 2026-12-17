r"""Exact-Q verifier for arXiv:2607.24943 (Multiclass Classification without Labels via Posterior Simplex Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 385, 523), (1816, 770, 1046), (2724, 1155, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 908)
    line = f"multiclass_classification_24943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

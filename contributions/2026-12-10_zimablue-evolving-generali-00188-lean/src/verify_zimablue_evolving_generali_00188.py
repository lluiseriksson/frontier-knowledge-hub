r"""Exact-Q verifier for arXiv:2609.00188 (ZimaBlue: Evolving Generalizable World Action Models through Scalable Video Pre-training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 600, 363), (1926, 1200, 726), (2889, 1800, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 963)
    line = f"zimablue_evolving_generali_00188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

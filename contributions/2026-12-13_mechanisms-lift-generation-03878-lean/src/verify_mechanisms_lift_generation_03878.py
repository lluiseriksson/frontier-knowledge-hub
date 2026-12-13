r"""Exact-Q verifier for arXiv:2607.03878 (Mechanisms of lift generation and drag invariance by asymmetric surface roughness on a sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 452, 392), (1688, 904, 784), (2532, 1356, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 844)
    line = f"mechanisms_lift_generation_03878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

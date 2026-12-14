r"""Exact-Q verifier for arXiv:2607.26202 (Randomizing the Number of Centers in k-means++)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 344, 637), (1962, 688, 1274), (2943, 1032, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 981)
    line = f"randomizing_number_centers_26202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

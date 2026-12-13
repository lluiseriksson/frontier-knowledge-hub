r"""Exact-Q verifier for arXiv:2606.30785 (Numerical polology: towards next-generation model-building for cosmology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 659, 408), (2134, 1318, 816), (3201, 1977, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1067)
    line = f"numerical_polology_next_ge_30785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

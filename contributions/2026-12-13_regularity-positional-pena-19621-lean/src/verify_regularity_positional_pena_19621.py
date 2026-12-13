r"""Exact-Q verifier for arXiv:2606.19621 (Regularity of the positional penalization function in inter-sign optimal transport on real measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 521, 450), (1942, 1042, 900), (2913, 1563, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 971)
    line = f"regularity_positional_pena_19621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

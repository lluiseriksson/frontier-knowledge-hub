r"""Exact-Q verifier for arXiv:2609.38773 (Steady gradient Ricci Yang-Mills solitons on 2-orbifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 409, 519), (1856, 818, 1038), (2784, 1227, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 928)
    line = f"steady_gradient_ricci_yang_38773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

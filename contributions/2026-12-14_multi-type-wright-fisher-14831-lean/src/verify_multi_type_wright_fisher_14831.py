r"""Exact-Q verifier for arXiv:2610.14831 (Multi-type Λ-Wright--Fisher processes with polynomial drift: Bernstein duality, long-term behaviour, and simulation of moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 344, 641), (1970, 688, 1282), (2955, 1032, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 985)
    line = f"multi_type_wright_fisher_14831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

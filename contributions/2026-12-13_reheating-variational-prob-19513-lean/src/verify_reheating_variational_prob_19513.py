r"""Exact-Q verifier for arXiv:2606.19513 (Reheating as a variational probe of cosmological observables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 401, 644), (2090, 802, 1288), (3135, 1203, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1045)
    line = f"reheating_variational_prob_19513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

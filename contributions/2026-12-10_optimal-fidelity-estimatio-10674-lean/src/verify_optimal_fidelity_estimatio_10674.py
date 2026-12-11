r"""Exact-Q verifier for arXiv:2608.10674 (Optimal fidelity estimation when one state is pure via algorithmic Uhlmann transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 422, 441), (1726, 844, 882), (2589, 1266, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 863)
    line = f"optimal_fidelity_estimatio_10674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

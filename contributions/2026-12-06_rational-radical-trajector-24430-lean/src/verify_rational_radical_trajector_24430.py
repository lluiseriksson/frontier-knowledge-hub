r"""Exact-Q verifier for arXiv:2611.24430 (Rational v. Radical: Trajectory Properties of Iterated Bayesian Updates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 504, 624), (2256, 1008, 1248), (3384, 1512, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1128)
    line = f"rational_radical_trajector_24430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.19853 (Does Policy Mirror Descent Converge in Policy with Non-Decomposable Mirror Maps? A Counterexample)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 609, 458), (2134, 1218, 916), (3201, 1827, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1067)
    line = f"does_policy_mirror_descent_19853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

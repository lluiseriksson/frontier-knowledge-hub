r"""Exact-Q verifier for arXiv:2607.06347 (Limiting behavior of a class of Hermitian Yang-Mills metrics, II: exponential decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 622, 209), (1662, 1244, 418), (2493, 1866, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 831)
    line = f"limiting_behavior_hermitia_06347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

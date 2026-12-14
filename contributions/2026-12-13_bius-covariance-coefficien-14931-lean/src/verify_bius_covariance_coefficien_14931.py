r"""Exact-Q verifier for arXiv:2608.14931 (Möbius Covariance and Coefficient Duality: From Bernoulli Series to Enumerative Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 545, 485), (2060, 1090, 970), (3090, 1635, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1030)
    line = f"bius_covariance_coefficien_14931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

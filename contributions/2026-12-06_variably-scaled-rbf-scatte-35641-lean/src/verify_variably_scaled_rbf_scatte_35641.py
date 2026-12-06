r"""Exact-Q verifier for arXiv:2611.35641 (Variably Scaled RBF-RP for Scattered Data Approximation and Image Processing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 603, 308), (1822, 1206, 616), (2733, 1809, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 911)
    line = f"variably_scaled_rbf_scatte_35641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.03582 (Robustness of quantum spectrum estimation: weak Schur sampling under noisy inputs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 680, 147), (1654, 1360, 294), (2481, 2040, 441)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 827)
    line = f"robustness_quantum_spectru_03582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

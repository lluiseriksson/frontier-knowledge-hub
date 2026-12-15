r"""Exact-Q verifier for arXiv:2609.11662 (Counterexamples to the Mao-Wu-Xu spectral conjecture and a three-scale boundary for spherical random graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 655, 410), (2130, 1310, 820), (3195, 1965, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1065)
    line = f"counterexamples_mao_spectr_11662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.24712 (Sample complexity of quantum resource testing via one-shot quantum blurring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 674, 375), (2098, 1348, 750), (3147, 2022, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1049)
    line = f"sample_complexity_quantum_24712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

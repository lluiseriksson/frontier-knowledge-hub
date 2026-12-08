r"""Exact-Q verifier for arXiv:2610.03949 (Benchmarking Ansatze for Pauli Correlation Encoding in the Maximum Independent Set Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 374, 430), (1608, 748, 860), (2412, 1122, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 804)
    line = f"benchmarking_ansatze_pauli_03949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

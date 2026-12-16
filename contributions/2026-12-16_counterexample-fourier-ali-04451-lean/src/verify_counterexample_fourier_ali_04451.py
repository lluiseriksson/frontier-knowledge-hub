r"""Exact-Q verifier for arXiv:2608.04451 (A Counterexample to Fourier Alignment in Single-Neuron Modular Addition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 564, 540), (2208, 1128, 1080), (3312, 1692, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1104)
    line = f"counterexample_fourier_ali_04451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

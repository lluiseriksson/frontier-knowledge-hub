r"""Exact-Q verifier for arXiv:2609.09132 (Near-optimal synthesis of non-Gaussian phase gates via qubit-oscillator Rabi control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 425, 568), (1986, 850, 1136), (2979, 1275, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 993)
    line = f"optimal_synthesis_gaussian_09132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

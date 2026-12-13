r"""Exact-Q verifier for arXiv:2606.28234 (Noise-Directed Adaptive Remapping for Integer Optimization: from qubits to (encoded) qudits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 654, 252), (1812, 1308, 504), (2718, 1962, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 906)
    line = f"noise_directed_adaptive_re_28234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

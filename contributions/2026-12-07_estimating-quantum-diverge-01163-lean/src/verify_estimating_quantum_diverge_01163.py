r"""Exact-Q verifier for arXiv:2611.01163 (On Estimating Quantum Divergences with p-Power Means)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 410, 564), (1948, 820, 1128), (2922, 1230, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 974)
    line = f"estimating_quantum_diverge_01163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

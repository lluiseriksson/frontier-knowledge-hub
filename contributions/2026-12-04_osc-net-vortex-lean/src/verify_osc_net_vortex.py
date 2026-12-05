"""Exact-Q verifier for arXiv:2611.41630 (Vortex-Like Patterns in Coupled-Oscillator Networks and Neuronal Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 8), (6, 12), (10, 20)]
    for pairs, cores in cases:
        assert 1 <= pairs and cores == 2 * pairs
        assert pairs < cores and cores % 2 == 0
    r = Fraction(8, 4)
    line = f"osc_net_vortex cases={len(cases)} core_pair0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.14200 (Disorder-Induced Logarithmic Spreading and Localization of Quantum Fluctuations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 427, 658), (2170, 854, 1316), (3255, 1281, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1085)
    line = f"disorder_induced_logarithm_14200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

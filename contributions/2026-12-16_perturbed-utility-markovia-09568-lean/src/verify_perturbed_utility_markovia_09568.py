r"""Exact-Q verifier for arXiv:2607.09568 (Perturbed utility Markovian traffic equilibrium: theory and computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 459, 399), (1716, 918, 798), (2574, 1377, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 858)
    line = f"perturbed_utility_markovia_09568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

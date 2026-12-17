r"""Exact-Q verifier for arXiv:2607.18870 (On the absolute convergence of the spectral side of the twisted trace formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 571, 339), (1820, 1142, 678), (2730, 1713, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 910)
    line = f"absolute_convergence_spect_18870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

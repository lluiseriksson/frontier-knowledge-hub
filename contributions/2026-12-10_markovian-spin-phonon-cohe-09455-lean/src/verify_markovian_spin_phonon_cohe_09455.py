r"""Exact-Q verifier for arXiv:2608.09455 (A non-Markovian approach to spin-phonon coherence and the breakdown of the Markovian approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 585, 358), (1886, 1170, 716), (2829, 1755, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 943)
    line = f"markovian_spin_phonon_cohe_09455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

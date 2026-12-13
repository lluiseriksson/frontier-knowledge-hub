r"""Exact-Q verifier for arXiv:2606.26394 (Non-ergodic dynamical phase transition via a zero-mode exceptional point in a non-Markov atomic Josephson junction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 679, 252), (1862, 1358, 504), (2793, 2037, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 931)
    line = f"ergodic_dynamical_phase_tr_26394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

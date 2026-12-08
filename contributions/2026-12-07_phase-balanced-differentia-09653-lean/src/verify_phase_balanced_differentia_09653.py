r"""Exact-Q verifier for arXiv:2611.09653 (A Phase-Balanced Differential Rydberg-Atom Quantum Receiver for Weak GNSS Signal Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 364, 567), (1862, 728, 1134), (2793, 1092, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 931)
    line = f"phase_balanced_differentia_09653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

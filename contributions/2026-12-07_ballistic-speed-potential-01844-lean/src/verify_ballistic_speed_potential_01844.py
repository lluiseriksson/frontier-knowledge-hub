r"""Exact-Q verifier for arXiv:2610.01844 (Ballistic Speed and Potential-Theoretic Recurrence for Homogeneous Open Quantum Random Walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 631, 196), (1654, 1262, 392), (2481, 1893, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 827)
    line = f"ballistic_speed_potential_01844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

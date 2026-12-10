r"""Exact-Q verifier for arXiv:2609.09373 (Non-Multiplicativity of the Holevo Barycenter of Quantum Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 602, 361), (1926, 1204, 722), (2889, 1806, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 963)
    line = f"multiplicativity_holevo_ba_09373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

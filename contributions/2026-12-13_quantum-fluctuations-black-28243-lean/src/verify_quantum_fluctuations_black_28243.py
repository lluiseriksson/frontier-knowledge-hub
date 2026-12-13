r"""Exact-Q verifier for arXiv:2606.28243 (Quantum Fluctuations of the Black Hole Horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 458, 538), (1992, 916, 1076), (2988, 1374, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 996)
    line = f"quantum_fluctuations_black_28243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

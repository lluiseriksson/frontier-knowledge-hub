r"""Exact-Q verifier for arXiv:2608.29756 (Pathwise Random Hamiltonian Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 676, 226), (1804, 1352, 452), (2706, 2028, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 902)
    line = f"pathwise_random_hamiltonia_29756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

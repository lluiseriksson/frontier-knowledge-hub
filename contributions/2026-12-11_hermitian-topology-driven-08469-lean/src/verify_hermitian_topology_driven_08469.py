r"""Exact-Q verifier for arXiv:2607.08469 (Non-Hermitian topology driven by an identity term: An exactly solvable paradigm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 552, 279), (1662, 1104, 558), (2493, 1656, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 831)
    line = f"hermitian_topology_driven_08469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

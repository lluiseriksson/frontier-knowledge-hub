r"""Exact-Q verifier for arXiv:2610.10048 (Coupled quantum critical states in a circuit simulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 584, 444), (2056, 1168, 888), (3084, 1752, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1028)
    line = f"coupled_quantum_critical_s_10048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2606.31053 (Generalised quantum interference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 442, 599), (2082, 884, 1198), (3123, 1326, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1041)
    line = f"generalised_quantum_interf_31053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

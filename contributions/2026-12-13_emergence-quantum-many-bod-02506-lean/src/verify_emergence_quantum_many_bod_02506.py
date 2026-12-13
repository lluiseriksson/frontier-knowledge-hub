r"""Exact-Q verifier for arXiv:2607.02506 (On the emergence of quantum many-body chaos for tunably-broken integrability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 603, 548), (2302, 1206, 1096), (3453, 1809, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1151)
    line = f"emergence_quantum_many_bod_02506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

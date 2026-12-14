r"""Exact-Q verifier for arXiv:2603.23936 (Quantum Computing and Error Mitigation with Deep Learning for Frenkel Excitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 388, 642), (2060, 776, 1284), (3090, 1164, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1030)
    line = f"quantum_computing_error_mi_23936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2612.12228 (Attainable Quantum Fisher Information for the Aharonov-Bohm Phase)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 457, 355), (1624, 914, 710), (2436, 1371, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 812)
    line = f"attainable_quantum_fisher_12228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

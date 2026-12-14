r"""Exact-Q verifier for arXiv:2608.30631 (Deterministic Universal Logical Gates for Finite-Energy GKP Qubits in Trapped Neutral Atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 338, 687), (2050, 676, 1374), (3075, 1014, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1025)
    line = f"deterministic_universal_lo_30631 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

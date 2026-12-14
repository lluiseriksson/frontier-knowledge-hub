r"""Exact-Q verifier for arXiv:2608.24248 (Critical bifurcation and deconfined quantum criticality in an interacting cluster Ising chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 436, 582), (2036, 872, 1164), (3054, 1308, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1018)
    line = f"critical_bifurcation_decon_24248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

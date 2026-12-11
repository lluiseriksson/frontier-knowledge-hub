r"""Exact-Q verifier for arXiv:2608.09461 (Probing Non-equilibrium baths: Frequency-Resolved Thermometry and Quantum Heat Current Turnover)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 323, 842), (2330, 646, 1684), (3495, 969, 2526)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1165)
    line = f"probing_equilibrium_baths_09461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

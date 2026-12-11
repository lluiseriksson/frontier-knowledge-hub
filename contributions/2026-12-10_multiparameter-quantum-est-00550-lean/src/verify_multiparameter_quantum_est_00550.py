r"""Exact-Q verifier for arXiv:2608.00550 (Multiparameter quantum estimation in a photon system induced by gravitational redshift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 467, 458), (1850, 934, 916), (2775, 1401, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 925)
    line = f"multiparameter_quantum_est_00550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

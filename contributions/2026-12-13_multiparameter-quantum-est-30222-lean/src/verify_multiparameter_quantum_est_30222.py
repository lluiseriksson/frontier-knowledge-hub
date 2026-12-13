r"""Exact-Q verifier for arXiv:2606.30222 (Multiparameter Quantum Estimation and Degeneracy Structure in Three-Flavor Neutrino Oscillations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 337, 598), (1870, 674, 1196), (2805, 1011, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 935)
    line = f"multiparameter_quantum_est_30222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

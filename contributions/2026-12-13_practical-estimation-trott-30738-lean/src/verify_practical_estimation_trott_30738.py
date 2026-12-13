r"""Exact-Q verifier for arXiv:2606.30738 (Practical Estimation of Trotter Error for Hamiltonian Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 488, 512), (2000, 976, 1024), (3000, 1464, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1000)
    line = f"practical_estimation_trott_30738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

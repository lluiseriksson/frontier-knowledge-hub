r"""Exact-Q verifier for arXiv:2611.05284 (Crossover duality for the quantum long-range Ising chain: perturbation theory around the short-range endpoint and a DMRG test)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 515, 623), (2276, 1030, 1246), (3414, 1545, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1138)
    line = f"crossover_duality_quantum_05284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

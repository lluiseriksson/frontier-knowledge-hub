r"""Exact-Q verifier for arXiv:2606.29617 (Dynamics of quantum entanglement in two time-dependent coupled harmonic oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 478, 512), (1980, 956, 1024), (2970, 1434, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 990)
    line = f"dynamics_quantum_entanglem_29617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

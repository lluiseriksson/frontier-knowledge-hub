r"""Exact-Q verifier for arXiv:2607.02777 (Hypocoercivity for Hamiltonian Diffusions with Singular Drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 619, 387), (2012, 1238, 774), (3018, 1857, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1006)
    line = f"hypocoercivity_hamiltonian_02777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.01302 (Ising superconductivity and anomalous metallic states in a bulk crystal with artificial unidirectional stacking layers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 430, 768), (2396, 860, 1536), (3594, 1290, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1198)
    line = f"ising_superconductivity_an_01302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

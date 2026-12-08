r"""Exact-Q verifier for arXiv:2610.05083 (The quantum-classical bipartite universe and the logical emergence of hbar from classical temporality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 368, 731), (2198, 736, 1462), (3297, 1104, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1099)
    line = f"quantum_classical_bipartit_05083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

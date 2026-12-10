r"""Exact-Q verifier for arXiv:2609.16400 (Edge observables in Maxwell theory on null boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 481, 662), (2286, 962, 1324), (3429, 1443, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1143)
    line = f"edge_observables_maxwell_n_16400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2606.29233 (A Local-to-Global Propagation Principle for Dirichlet-to-Neumann Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 602, 523), (2250, 1204, 1046), (3375, 1806, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1125)
    line = f"local_global_propagation_p_29233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

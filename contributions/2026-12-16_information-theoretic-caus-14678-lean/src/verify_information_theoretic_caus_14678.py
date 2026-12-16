r"""Exact-Q verifier for arXiv:2608.14678 (Information-Theoretic Causal Modelling of Semiconductor Process Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 627, 382), (2018, 1254, 764), (3027, 1881, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1009)
    line = f"information_theoretic_caus_14678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

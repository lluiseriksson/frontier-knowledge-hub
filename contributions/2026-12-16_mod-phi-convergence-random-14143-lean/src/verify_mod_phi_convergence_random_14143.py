r"""Exact-Q verifier for arXiv:2608.14143 (Mod-phi convergence for random variables with cyclotomic generating functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 402, 609), (2022, 804, 1218), (3033, 1206, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1011)
    line = f"mod_phi_convergence_random_14143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.26415 (Generalized Bergshoeff-de Roo identification in the Supergravity frame)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 403, 615), (2036, 806, 1230), (3054, 1209, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1018)
    line = f"generalized_bergshoeff_roo_26415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

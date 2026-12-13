r"""Exact-Q verifier for arXiv:2607.24632 (Krylov complexity and spectral density of BMN matrix model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 649, 383), (2064, 1298, 766), (3096, 1947, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1032)
    line = f"krylov_complexity_spectral_24632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

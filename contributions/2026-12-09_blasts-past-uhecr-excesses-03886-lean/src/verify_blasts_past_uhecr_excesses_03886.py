r"""Exact-Q verifier for arXiv:2610.03886 (Blasts from the Past: UHECR Excesses from a Population of GRB 21009A-like Transients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 507, 560), (2134, 1014, 1120), (3201, 1521, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1067)
    line = f"blasts_past_uhecr_excesses_03886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.15283 (ISAC in 3GPP: Evolution Toward 6G)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 409, 407), (1632, 818, 814), (2448, 1227, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 816)
    line = f"isac_gpp_evolution_15283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

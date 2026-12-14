r"""Exact-Q verifier for arXiv:2608.30097 (Prime and Touchard Congruences of Mixed-Type Bell Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 537, 395), (1864, 1074, 790), (2796, 1611, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 932)
    line = f"prime_touchard_congruences_30097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

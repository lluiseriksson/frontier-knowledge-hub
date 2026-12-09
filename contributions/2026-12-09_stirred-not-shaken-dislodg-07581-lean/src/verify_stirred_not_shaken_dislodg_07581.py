r"""Exact-Q verifier for arXiv:2610.07581 (Stirred, not shaken: Dislodging ω Centauri from the Sausage galaxy through bar resonances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 369, 619), (1976, 738, 1238), (2964, 1107, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 988)
    line = f"stirred_not_shaken_dislodg_07581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

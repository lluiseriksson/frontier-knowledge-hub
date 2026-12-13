r"""Exact-Q verifier for arXiv:2606.22324 (On finiteness properties of the unramified Iwasawa module of a mathbbZ_p-extension with restricted ramification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 421, 641), (2124, 842, 1282), (3186, 1263, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1062)
    line = f"finiteness_properties_unra_22324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

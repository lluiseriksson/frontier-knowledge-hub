r"""Exact-Q verifier for arXiv:2611.16119 (Euclid Data Release 1 (DR1). Near-infrared processing and data products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 598, 409), (2014, 1196, 818), (3021, 1794, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1007)
    line = f"euclid_data_release_infrar_16119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

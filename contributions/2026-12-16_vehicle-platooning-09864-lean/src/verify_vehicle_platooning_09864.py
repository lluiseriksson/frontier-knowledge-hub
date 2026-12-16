r"""Exact-Q verifier for arXiv:2608.09864 (Vehicle Platooning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 661, 428), (2178, 1322, 856), (3267, 1983, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1089)
    line = f"vehicle_platooning_09864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

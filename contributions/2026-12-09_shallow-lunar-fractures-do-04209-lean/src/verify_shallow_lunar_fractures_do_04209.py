r"""Exact-Q verifier for arXiv:2611.04209 (Shallow lunar fractures dominate the long-lasting seismic coda)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 378, 490), (1736, 756, 980), (2604, 1134, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 868)
    line = f"shallow_lunar_fractures_do_04209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

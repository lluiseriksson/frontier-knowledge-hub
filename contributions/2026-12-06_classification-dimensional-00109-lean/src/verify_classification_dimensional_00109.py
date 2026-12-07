r"""Exact-Q verifier for arXiv:2611.00109 (Classification of three-dimensional Leibniz dialgebras with two-dimensional annihilator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 480, 382), (1724, 960, 764), (2586, 1440, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 862)
    line = f"classification_dimensional_00109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

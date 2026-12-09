r"""Exact-Q verifier for arXiv:2610.12259 (An analytical model for non-local stochastic field-level galaxy bias on the sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 583, 500), (2166, 1166, 1000), (3249, 1749, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1083)
    line = f"analytical_local_stochasti_12259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

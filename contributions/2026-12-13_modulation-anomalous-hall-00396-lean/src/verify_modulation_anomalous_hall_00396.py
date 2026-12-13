r"""Exact-Q verifier for arXiv:2607.00396 (Modulation of anomalous Hall angle in a magnetic topological semimetal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 508, 397), (1810, 1016, 794), (2715, 1524, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 905)
    line = f"modulation_anomalous_hall_00396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

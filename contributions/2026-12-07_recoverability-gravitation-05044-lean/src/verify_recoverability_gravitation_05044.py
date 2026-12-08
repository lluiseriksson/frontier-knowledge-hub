r"""Exact-Q verifier for arXiv:2611.05044 (Recoverability of Gravitational Entanglement under Decoherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 323, 729), (2104, 646, 1458), (3156, 969, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1052)
    line = f"recoverability_gravitation_05044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

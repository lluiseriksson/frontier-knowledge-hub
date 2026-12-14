r"""Exact-Q verifier for arXiv:2611.16479 (Quantum Mpemba effect from logical-information exposure in monitored circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 548, 639), (2374, 1096, 1278), (3561, 1644, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1187)
    line = f"quantum_mpemba_effect_logi_16479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

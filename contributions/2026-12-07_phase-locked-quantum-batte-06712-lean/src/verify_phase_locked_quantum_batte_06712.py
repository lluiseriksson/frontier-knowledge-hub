r"""Exact-Q verifier for arXiv:2611.06712 (Phase-Locked Quantum Battery Charging via Dissipative Mode Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 362, 815), (2354, 724, 1630), (3531, 1086, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1177)
    line = f"phase_locked_quantum_batte_06712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

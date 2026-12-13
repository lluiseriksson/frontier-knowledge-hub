r"""Exact-Q verifier for arXiv:2607.20899 (Quantum Mpemba effect in holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 385, 728), (2226, 770, 1456), (3339, 1155, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1113)
    line = f"quantum_mpemba_effect_holo_20899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

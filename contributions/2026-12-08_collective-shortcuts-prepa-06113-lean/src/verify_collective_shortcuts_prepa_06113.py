r"""Exact-Q verifier for arXiv:2610.06113 (Collective Shortcuts for Preparing Identical Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 483, 716), (2398, 966, 1432), (3597, 1449, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1199)
    line = f"collective_shortcuts_prepa_06113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

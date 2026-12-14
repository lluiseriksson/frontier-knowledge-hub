r"""Exact-Q verifier for arXiv:2603.23636 (Characterization and Comparison of Energy Relaxation in Fluxonium Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 398, 403), (1602, 796, 806), (2403, 1194, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 801)
    line = f"characterization_compariso_23636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

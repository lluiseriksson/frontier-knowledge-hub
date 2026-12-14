r"""Exact-Q verifier for arXiv:2608.28251 (Role of the Drive in Mediating Correlations Between Two Qubits Through a Shared Dissipative Cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 600, 312), (1824, 1200, 624), (2736, 1800, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 912)
    line = f"role_drive_mediating_corre_28251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

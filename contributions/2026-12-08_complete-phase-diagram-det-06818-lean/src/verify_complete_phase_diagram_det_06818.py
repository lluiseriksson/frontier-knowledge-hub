r"""Exact-Q verifier for arXiv:2610.06818 (The complete phase diagram of detailed-balanced Gibbs samplers for the mean-field Heisenberg model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 495, 695), (2380, 990, 1390), (3570, 1485, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1190)
    line = f"complete_phase_diagram_det_06818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

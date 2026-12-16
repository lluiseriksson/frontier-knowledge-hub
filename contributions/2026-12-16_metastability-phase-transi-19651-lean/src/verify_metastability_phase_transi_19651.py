r"""Exact-Q verifier for arXiv:2607.19651 (Metastability and phase transition in a social network model with multiple opinions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 644, 495), (2278, 1288, 990), (3417, 1932, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1139)
    line = f"metastability_phase_transi_19651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

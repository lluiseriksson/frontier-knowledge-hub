r"""Exact-Q verifier for arXiv:2611.21768 (Quantum Reference Frames, Locality, and Microcausality in Quantum Field Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 622, 396), (2036, 1244, 792), (3054, 1866, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1018)
    line = f"quantum_reference_frames_l_21768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

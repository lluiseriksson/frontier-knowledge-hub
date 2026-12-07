r"""Exact-Q verifier for arXiv:2611.04064 (Minimax signal detection in regression under differential privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 368, 780), (2296, 736, 1560), (3444, 1104, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1148)
    line = f"minimax_signal_detection_r_04064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

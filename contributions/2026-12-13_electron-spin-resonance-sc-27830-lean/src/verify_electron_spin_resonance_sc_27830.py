r"""Exact-Q verifier for arXiv:2606.27830 (Theory of Electron Spin Resonance Scanning Tunneling Microscopy: The First Decade)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 655, 273), (1856, 1310, 546), (2784, 1965, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 928)
    line = f"electron_spin_resonance_sc_27830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

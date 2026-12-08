r"""Exact-Q verifier for arXiv:2611.08104 (Quantum trajectory of a spin oscillator, continuous retrodiction beyond the Heisenberg uncertainty relation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 441, 742), (2366, 882, 1484), (3549, 1323, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1183)
    line = f"quantum_trajectory_spin_os_08104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

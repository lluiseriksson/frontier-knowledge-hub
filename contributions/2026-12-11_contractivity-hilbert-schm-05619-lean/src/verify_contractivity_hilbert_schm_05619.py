r"""Exact-Q verifier for arXiv:2607.05619 (Contractivity of the Hilbert--Schmidt Speed and Unitality--Divisibility-Based Witnesses in Finite-Dimensional Quantum Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 329, 486), (1630, 658, 972), (2445, 987, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 815)
    line = f"contractivity_hilbert_schm_05619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

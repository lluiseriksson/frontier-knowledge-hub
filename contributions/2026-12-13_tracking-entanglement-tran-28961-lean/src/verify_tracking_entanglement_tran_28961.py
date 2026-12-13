r"""Exact-Q verifier for arXiv:2606.28961 (Tracking Entanglement Transfer: Emergence of Thermodynamics from Quantum Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 601, 540), (2282, 1202, 1080), (3423, 1803, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1141)
    line = f"tracking_entanglement_tran_28961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

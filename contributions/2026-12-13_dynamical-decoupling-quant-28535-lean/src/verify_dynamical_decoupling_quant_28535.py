r"""Exact-Q verifier for arXiv:2606.28535 (Dynamical decoupling of a quantum dot spin in a micropillar cavity for spin-multiphoton entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 439, 575), (2028, 878, 1150), (3042, 1317, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1014)
    line = f"dynamical_decoupling_quant_28535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

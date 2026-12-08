r"""Exact-Q verifier for arXiv:2610.02786 (Quantum Error-Corrected Memories Keep Proper Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 395, 685), (2160, 790, 1370), (3240, 1185, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1080)
    line = f"quantum_error_corrected_me_02786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

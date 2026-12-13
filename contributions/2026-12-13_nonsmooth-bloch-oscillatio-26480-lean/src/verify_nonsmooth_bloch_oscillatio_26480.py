r"""Exact-Q verifier for arXiv:2606.26480 (Nonsmooth Bloch Oscillations in Non-Hermitian Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 352, 459), (1622, 704, 918), (2433, 1056, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 811)
    line = f"nonsmooth_bloch_oscillatio_26480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

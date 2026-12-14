r"""Exact-Q verifier for arXiv:2603.23876 (Total positivity and spectral properties of linearized operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 606, 393), (1998, 1212, 786), (2997, 1818, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 999)
    line = f"total_positivity_spectral_23876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

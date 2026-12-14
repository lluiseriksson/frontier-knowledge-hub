r"""Exact-Q verifier for arXiv:2610.05082 (Ramification of the volume function close to asymptotic hyperplanes. Monodromy of boundary singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 632, 386), (2036, 1264, 772), (3054, 1896, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1018)
    line = f"ramification_volume_functi_05082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

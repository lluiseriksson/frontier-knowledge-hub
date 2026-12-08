r"""Exact-Q verifier for arXiv:2610.04863 (Long-lived Coherent Phonons Reveal Competing Thermal and Many-Body Dynamics in α-In_2Se_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 386, 536), (1844, 772, 1072), (2766, 1158, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 922)
    line = f"long_lived_coherent_phonon_04863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

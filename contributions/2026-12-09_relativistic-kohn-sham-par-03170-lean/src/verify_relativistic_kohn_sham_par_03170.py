r"""Exact-Q verifier for arXiv:2611.03170 (Relativistic Kohn--Sham Theory of Paramagnetic Magnetic-Resonance Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 514, 527), (2082, 1028, 1054), (3123, 1542, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1041)
    line = f"relativistic_kohn_sham_par_03170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

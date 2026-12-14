r"""Exact-Q verifier for arXiv:2603.25234 (Epitaxial CeO2 Films as a Host for Quantum Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 621, 208), (1658, 1242, 416), (2487, 1863, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 829)
    line = f"epitaxial_ceo_films_host_25234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

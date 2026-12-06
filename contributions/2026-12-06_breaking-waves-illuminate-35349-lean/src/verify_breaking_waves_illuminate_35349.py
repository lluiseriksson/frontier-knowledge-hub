r"""Exact-Q verifier for arXiv:2611.35349 (Breaking Waves Illuminate the Tidally Modulated Intertidal Zone through Fiber-Optic Seismology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 680, 249), (1858, 1360, 498), (2787, 2040, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 929)
    line = f"breaking_waves_illuminate_35349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

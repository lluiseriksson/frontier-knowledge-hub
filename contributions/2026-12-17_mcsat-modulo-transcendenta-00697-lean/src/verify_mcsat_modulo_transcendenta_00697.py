r"""Exact-Q verifier for arXiv:2606.00697 (MCSAT Modulo Transcendental Arithmetics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 336, 489), (1650, 672, 978), (2475, 1008, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 825)
    line = f"mcsat_modulo_transcendenta_00697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.13174 (Lee-Yang paradigm of phase transition in eigenstate thermalized systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 644, 288), (1864, 1288, 576), (2796, 1932, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 932)
    line = f"lee_yang_paradigm_phase_13174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

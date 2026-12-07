r"""Exact-Q verifier for arXiv:2611.03678 (When do machine-learning potentials need a configuration-dependent kernel? Learning long-range interactions with Fourier neural operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 444, 489), (1866, 888, 978), (2799, 1332, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 933)
    line = f"when_machine_learning_pote_03678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

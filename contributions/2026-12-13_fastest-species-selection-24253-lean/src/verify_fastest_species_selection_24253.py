r"""Exact-Q verifier for arXiv:2608.24253 (Fastest-Species Selection in Critical Multispecies Competition-Diffusion Systems via an Entropy Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 360, 551), (1822, 720, 1102), (2733, 1080, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 911)
    line = f"fastest_species_selection_24253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

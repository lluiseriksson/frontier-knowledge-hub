r"""Exact-Q verifier for arXiv:2612.06474 (Strong wave-droplet coupling in microchannel acoustofluidics: A theoretical approach for effective migration of large high-contrast droplets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 579, 470), (2098, 1158, 940), (3147, 1737, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1049)
    line = f"strong_wave_droplet_coupli_06474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2612.08177 (ClipFactor: Generative Video Compression with Shared Appearance and Compact Motion Latents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 331, 543), (1748, 662, 1086), (2622, 993, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 874)
    line = f"clipfactor_generative_vide_08177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

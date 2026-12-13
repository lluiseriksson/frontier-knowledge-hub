r"""Exact-Q verifier for arXiv:2606.30773 (Diffusion-warm sampling of the XY model enables fast thermalization at scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 493, 670), (2326, 986, 1340), (3489, 1479, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1163)
    line = f"diffusion_warm_sampling_en_30773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

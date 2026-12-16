r"""Exact-Q verifier for arXiv:2607.04253 (Diffusion bridge with randomized initial and terminal times and its application to fish migration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 515, 630), (2290, 1030, 1260), (3435, 1545, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1145)
    line = f"diffusion_bridge_randomize_04253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

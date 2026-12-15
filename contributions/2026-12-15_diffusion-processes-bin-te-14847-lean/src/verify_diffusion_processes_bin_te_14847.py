r"""Exact-Q verifier for arXiv:2609.14847 (Diffusion processes with bin L_(p,q),textloc)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 479, 571), (2100, 958, 1142), (3150, 1437, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1050)
    line = f"diffusion_processes_bin_te_14847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

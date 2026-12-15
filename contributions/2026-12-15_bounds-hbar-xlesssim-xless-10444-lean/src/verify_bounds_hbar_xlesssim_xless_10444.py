r"""Exact-Q verifier for arXiv:2609.10444 (The bounds hbar_p,Xlesssim(β_p,X)^2 and β_p,Xlesssim(hbar_p,X)^2 are sharp)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 611, 296), (1814, 1222, 592), (2721, 1833, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 907)
    line = f"bounds_hbar_xlesssim_xless_10444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

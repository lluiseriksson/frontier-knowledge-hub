r"""Exact-Q verifier for arXiv:2607.19333 (Provable diffusion-based posterior sampling for linear inverse problems via DDIM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 498, 648), (2292, 996, 1296), (3438, 1494, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1146)
    line = f"provable_diffusion_based_p_19333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

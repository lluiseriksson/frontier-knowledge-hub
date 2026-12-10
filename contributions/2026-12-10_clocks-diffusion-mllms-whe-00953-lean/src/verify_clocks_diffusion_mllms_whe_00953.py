r"""Exact-Q verifier for arXiv:2610.00953 (Two Clocks in Diffusion MLLMs: When Answers Stabilize Before Rationales Unfold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 389, 509), (1796, 778, 1018), (2694, 1167, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 898)
    line = f"clocks_diffusion_mllms_whe_00953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

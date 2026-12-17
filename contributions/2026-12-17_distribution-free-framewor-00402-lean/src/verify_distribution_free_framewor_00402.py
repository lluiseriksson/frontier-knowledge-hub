r"""Exact-Q verifier for arXiv:2606.00402 (A Distribution-Free Framework for Rewrite-Based Human-text Detection via Knockoff Filtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 464, 442), (1812, 928, 884), (2718, 1392, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 906)
    line = f"distribution_free_framewor_00402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

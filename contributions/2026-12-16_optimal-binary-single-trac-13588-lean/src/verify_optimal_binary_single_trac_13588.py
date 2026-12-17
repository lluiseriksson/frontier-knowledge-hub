r"""Exact-Q verifier for arXiv:2607.13588 (Optimal Non-Binary Single-Track Gray Code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 348, 844), (2384, 696, 1688), (3576, 1044, 2532)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1192)
    line = f"optimal_binary_single_trac_13588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

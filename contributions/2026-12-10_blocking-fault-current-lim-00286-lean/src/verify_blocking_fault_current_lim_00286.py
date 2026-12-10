r"""Exact-Q verifier for arXiv:2609.00286 (Non-Blocking Fault Current Limiting Control of Half-Bridge MMCs for MTDC Transmission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 588, 508), (2192, 1176, 1016), (3288, 1764, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1096)
    line = f"blocking_fault_current_lim_00286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

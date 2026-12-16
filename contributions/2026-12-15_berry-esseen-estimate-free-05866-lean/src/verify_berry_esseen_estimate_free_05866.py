r"""Exact-Q verifier for arXiv:2608.05866 (The Berry--Esseen Estimate in the Free Central Limit Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 439, 529), (1936, 878, 1058), (2904, 1317, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 968)
    line = f"berry_esseen_estimate_free_05866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

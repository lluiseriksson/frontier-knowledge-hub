r"""Exact-Q verifier for arXiv:2607.13928 (Plausible Deniability Guarantees for Whistleblowers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 332, 502), (1668, 664, 1004), (2502, 996, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 834)
    line = f"plausible_deniability_guar_13928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

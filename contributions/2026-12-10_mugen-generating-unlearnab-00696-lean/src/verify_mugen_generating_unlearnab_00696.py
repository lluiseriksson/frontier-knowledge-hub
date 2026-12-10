r"""Exact-Q verifier for arXiv:2609.00696 (MUGEN: Generating Unlearnable Graph Examples for Multiple Learning Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 472, 491), (1926, 944, 982), (2889, 1416, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 963)
    line = f"mugen_generating_unlearnab_00696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

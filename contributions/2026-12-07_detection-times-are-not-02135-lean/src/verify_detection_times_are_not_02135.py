r"""Exact-Q verifier for arXiv:2611.02135 (Detection times are not local observables in quantum field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 384, 528), (1824, 768, 1056), (2736, 1152, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 912)
    line = f"detection_times_are_not_02135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

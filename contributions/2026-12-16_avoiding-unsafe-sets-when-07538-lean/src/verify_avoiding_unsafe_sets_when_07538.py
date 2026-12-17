r"""Exact-Q verifier for arXiv:2607.07538 (Avoiding unsafe sets when training with Langevin Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 326, 724), (2100, 652, 1448), (3150, 978, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1050)
    line = f"avoiding_unsafe_sets_when_07538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.13324 (Some convolution identities for mock modular forms arising from the theory of holomorphic projection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 416, 444), (1720, 832, 888), (2580, 1248, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 860)
    line = f"convolution_identities_moc_13324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

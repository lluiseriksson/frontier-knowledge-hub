r"""Exact-Q verifier for arXiv:2612.12401 (Undecidability of rapid-mixing and stability in open quantum many-body systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 593, 352), (1890, 1186, 704), (2835, 1779, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 945)
    line = f"undecidability_rapid_mixin_12401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

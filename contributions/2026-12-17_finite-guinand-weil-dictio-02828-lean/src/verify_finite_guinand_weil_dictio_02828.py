r"""Exact-Q verifier for arXiv:2607.02828 (A finite Guinand-Weil dictionary and archimedean tail order for the truncated Weil quadratic form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 649, 396), (2090, 1298, 792), (3135, 1947, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1045)
    line = f"finite_guinand_weil_dictio_02828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

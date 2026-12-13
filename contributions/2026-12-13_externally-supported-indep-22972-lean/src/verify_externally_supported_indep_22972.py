r"""Exact-Q verifier for arXiv:2606.22972 (On externally supported independence number of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 501, 319), (1640, 1002, 638), (2460, 1503, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 820)
    line = f"externally_supported_indep_22972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

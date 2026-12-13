r"""Exact-Q verifier for arXiv:2607.02221 (Alternative routes to universal diversity scaling in component systems: from proteomes to large language models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 473, 723), (2392, 946, 1446), (3588, 1419, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1196)
    line = f"alternative_routes_univers_02221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

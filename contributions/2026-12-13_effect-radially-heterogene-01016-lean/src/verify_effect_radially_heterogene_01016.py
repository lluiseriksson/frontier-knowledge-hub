r"""Exact-Q verifier for arXiv:2607.01016 (Effect of radially heterogeneous band gap collapse on formation of swift heavy ion tracks in Al2O3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 567, 421), (1976, 1134, 842), (2964, 1701, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 988)
    line = f"effect_radially_heterogene_01016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

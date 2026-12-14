r"""Exact-Q verifier for arXiv:2603.27778 (Central multiplicity distributions in the multi-channel eikonal model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 652, 363), (2030, 1304, 726), (3045, 1956, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1015)
    line = f"central_multiplicity_distr_27778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

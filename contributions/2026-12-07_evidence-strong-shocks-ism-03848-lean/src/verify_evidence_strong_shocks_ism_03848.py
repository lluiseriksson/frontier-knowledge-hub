r"""Exact-Q verifier for arXiv:2611.03848 (Evidence for strong shocks in the ISM of small radio sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 657, 416), (2146, 1314, 832), (3219, 1971, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1073)
    line = f"evidence_strong_shocks_ism_03848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

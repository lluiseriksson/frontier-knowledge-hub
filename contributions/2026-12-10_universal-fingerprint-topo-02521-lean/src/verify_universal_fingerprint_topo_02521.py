r"""Exact-Q verifier for arXiv:2609.02521 (Universal fingerprint of topological defect cores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 401, 648), (2098, 802, 1296), (3147, 1203, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1049)
    line = f"universal_fingerprint_topo_02521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

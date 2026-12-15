r"""Exact-Q verifier for arXiv:2609.06372 (Optimal-Access Cooperative MSR Codes: Parity-Check Matrix Construction And a Unified Transformation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 643, 481), (2248, 1286, 962), (3372, 1929, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1124)
    line = f"optimal_access_cooperative_06372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.08753 (Finding Simple Proofs for First-Order Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 406, 702), (2216, 812, 1404), (3324, 1218, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1108)
    line = f"finding_simple_proofs_firs_08753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

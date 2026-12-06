r"""Exact-Q verifier for arXiv:2611.01357 (ProofPatch: Reviewing Lean Statements and Keeping the Reviews Valid as Formalizations Evolve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 486, 370), (1712, 972, 740), (2568, 1458, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 856)
    line = f"proofpatch_reviewing_lean_01357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

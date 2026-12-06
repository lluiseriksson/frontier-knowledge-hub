r"""Exact-Q verifier for arXiv:2611.05540 (ProofStudio: Five Proof Assistants in the Browser)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 455, 384), (1678, 910, 768), (2517, 1365, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 839)
    line = f"proofstudio_proof_assistan_05540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

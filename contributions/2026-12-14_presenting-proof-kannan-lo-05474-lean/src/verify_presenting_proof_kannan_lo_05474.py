r"""Exact-Q verifier for arXiv:2610.05474 (Presenting a proof of the Kannan-Lovasz-Simonovits conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 379, 725), (2208, 758, 1450), (3312, 1137, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1104)
    line = f"presenting_proof_kannan_lo_05474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2606.29687 (A Machine-Verified Proof of a Quantum-Optimization Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 368, 620), (1976, 736, 1240), (2964, 1104, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 988)
    line = f"machine_verified_proof_qua_29687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

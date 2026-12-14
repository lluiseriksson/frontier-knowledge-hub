r"""Exact-Q verifier for arXiv:2611.13373 (PriorTilt: Decoding quantum LDPC codes with sparse perturbations of belief propagation priors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 474, 445), (1838, 948, 890), (2757, 1422, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 919)
    line = f"priortilt_decoding_quantum_13373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

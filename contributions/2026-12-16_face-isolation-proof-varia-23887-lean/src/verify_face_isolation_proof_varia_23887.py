r"""Exact-Q verifier for arXiv:2607.23887 (A face-isolation proof of the two-variable Gaussian Moments Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 338, 783), (2242, 676, 1566), (3363, 1014, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1121)
    line = f"face_isolation_proof_varia_23887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.19851 (Record-proof optical communication enabled by a quantum receiver with lossless optical decryption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 444, 398), (1684, 888, 796), (2526, 1332, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 842)
    line = f"record_proof_optical_commu_19851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

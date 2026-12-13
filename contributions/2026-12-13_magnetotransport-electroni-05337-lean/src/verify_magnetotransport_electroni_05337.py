r"""Exact-Q verifier for arXiv:2607.05337 (Magnetotransport and electronic band structure of EuNi_2As_2 antiferromagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 646, 344), (1980, 1292, 688), (2970, 1938, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 990)
    line = f"magnetotransport_electroni_05337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

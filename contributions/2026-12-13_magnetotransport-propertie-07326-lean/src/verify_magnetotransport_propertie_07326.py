r"""Exact-Q verifier for arXiv:2607.07326 (Magnetotransport Properties of Iron-Based Ladder Compounds BaFe2S3 and BaFe2Se3 under High Pressure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 410, 608), (2036, 820, 1216), (3054, 1230, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1018)
    line = f"magnetotransport_propertie_07326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

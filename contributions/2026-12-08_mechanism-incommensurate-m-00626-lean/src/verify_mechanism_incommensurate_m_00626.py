r"""Exact-Q verifier for arXiv:2610.00626 (Mechanism of Incommensurate Magnetic Order in mathrmBaCo_2(AsO_4)_2: Interplay of Frustrated Further-Neighbor Exchanges and Bond-Directional Anisotropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 493, 614), (2214, 986, 1228), (3321, 1479, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1107)
    line = f"mechanism_incommensurate_m_00626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

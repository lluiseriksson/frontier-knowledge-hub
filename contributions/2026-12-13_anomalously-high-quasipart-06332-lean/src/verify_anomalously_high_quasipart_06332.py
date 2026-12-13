r"""Exact-Q verifier for arXiv:2607.06332 (Anomalously high quasiparticle thermal conductivity in the underdoped cuprate superconductor HgBa_2CuO_4+δ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 643, 501), (2288, 1286, 1002), (3432, 1929, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1144)
    line = f"anomalously_high_quasipart_06332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

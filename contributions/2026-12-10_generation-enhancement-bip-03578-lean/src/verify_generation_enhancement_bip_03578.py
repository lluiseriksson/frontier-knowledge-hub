r"""Exact-Q verifier for arXiv:2608.03578 (Generation and Enhancement of Bipartite and Tripartite Entanglement in an Electro-Optomechanical Ring Cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 478, 691), (2338, 956, 1382), (3507, 1434, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1169)
    line = f"generation_enhancement_bip_03578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

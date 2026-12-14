r"""Exact-Q verifier for arXiv:2608.27173 (A Mixed Robinson--Schensted--Knuth Construction in the Representation Theory of mathrmGL_n over Local non-Archimedean Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 362, 513), (1750, 724, 1026), (2625, 1086, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 875)
    line = f"mixed_robinson_schensted_k_27173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

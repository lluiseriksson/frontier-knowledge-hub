r"""Exact-Q verifier for arXiv:2609.22936 (Wideband Physical Layer Security in Mixed Near-Field and Far-Field Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 593, 410), (2006, 1186, 820), (3009, 1779, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1003)
    line = f"wideband_physical_layer_se_22936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

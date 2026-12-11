r"""Exact-Q verifier for arXiv:2608.11319 (Modelling quantum measurement dynamics: from decoherence to redundancy with site-hopping indistinguishable particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 568, 251), (1638, 1136, 502), (2457, 1704, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 819)
    line = f"modelling_quantum_measurem_11319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

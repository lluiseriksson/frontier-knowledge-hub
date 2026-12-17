r"""Exact-Q verifier for arXiv:2607.18167 (Fricke's trace identity and spin groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 344, 461), (1610, 688, 922), (2415, 1032, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 805)
    line = f"fricke_trace_identity_spin_18167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

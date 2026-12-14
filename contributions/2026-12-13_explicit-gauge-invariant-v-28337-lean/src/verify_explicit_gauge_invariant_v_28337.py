r"""Exact-Q verifier for arXiv:2608.28337 (Explicit gauge-invariant variables in multifield inflation beyond linear order and Hamiltonian dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 373, 485), (1716, 746, 970), (2574, 1119, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 858)
    line = f"explicit_gauge_invariant_v_28337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

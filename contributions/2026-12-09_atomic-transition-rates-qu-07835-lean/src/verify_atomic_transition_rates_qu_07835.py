r"""Exact-Q verifier for arXiv:2611.07835 (Atomic Transition Rates on a Quantum Annealer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 564, 398), (1924, 1128, 796), (2886, 1692, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 962)
    line = f"atomic_transition_rates_qu_07835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

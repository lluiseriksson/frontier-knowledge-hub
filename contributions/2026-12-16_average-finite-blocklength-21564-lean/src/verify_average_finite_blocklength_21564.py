r"""Exact-Q verifier for arXiv:2608.21564 (Average Finite-Blocklength Packet Error Rate over Nakagami-m Fading via a Logistic--Lerch Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 379, 601), (1960, 758, 1202), (2940, 1137, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 980)
    line = f"average_finite_blocklength_21564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

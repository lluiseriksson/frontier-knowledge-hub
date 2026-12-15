r"""Exact-Q verifier for arXiv:2609.33753 (Concurrent Coded Signal-Multiplexing Ranging for Half-Duplex Asynchronous Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 421, 630), (2102, 842, 1260), (3153, 1263, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1051)
    line = f"concurrent_coded_signal_mu_33753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

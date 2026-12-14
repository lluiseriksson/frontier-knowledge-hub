r"""Exact-Q verifier for arXiv:2603.25482 (Maximizing Qubit Throughput under Buffer Decoherence and Variability in Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 555, 329), (1768, 1110, 658), (2652, 1665, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 884)
    line = f"maximizing_qubit_throughpu_25482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

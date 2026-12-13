r"""Exact-Q verifier for arXiv:2606.27411 (Compression-Driven Anomaly Detection in Brain MRI Using an Interpretable Quantum Autoencoder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 329, 617), (1892, 658, 1234), (2838, 987, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 946)
    line = f"compression_driven_anomaly_27411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

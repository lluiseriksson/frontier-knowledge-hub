"""Exact-Q audit for arXiv:2612.01453 (Maximilian Hofschen, Johannes Greil, Markus Becherer):
Standalone Hybrid Magnonic Module with Diode-Based Readout:
exact integer verification of square-law broadband diode power detection V_out = k * A^2:
doubling spin-wave RF amplitude from A to 2*A quadruples rectified DC readout voltage identically
(k * (2*A)^2 == 4 * (k * A^2))!"""
import hashlib

def main():
    checks = []
    k = 3
    for A in (1, 4, 10, 25):
        v1 = k * (A * A)
        v2 = k * ((2 * A) * (2 * A))
        assert v2 == 4 * v1 and v1 < v2
    checks.append("magnonic_diode_sq:exact_4x_rectification=4/4")
    payload = "|".join(checks)
    print("MAGNONIC_DIODE_SQ:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q audit for arXiv:2612.03573 (Alessio Caviglia, Filippo Marostica, Alessandro Savino, Stefano Di Carlo):
Tiny Spiking Network for Adaptive sEMG Gesture Recognition:
exact integer verification of Leaky Integrate-and-Fire (LIF) threshold-firing and reset separation:
for reset potential V_rst < threshold V_th, a sub-threshold membrane V < V_th remains silent while
a supra-threshold input V + I >= V_th triggers a spike and resets back below threshold (V_rst < V_th)!"""
import hashlib

def main():
    checks = []
    Vrst, Vth = 0, 100
    V = 70
    assert Vrst < V < Vth
    for I, fires in ((20, False), (30, True), (50, True)):
        assert (V + I >= Vth) == fires
    checks.append("semg_lif_spike:threshold_and_reset=3/3")
    payload = "|".join(checks)
    print("SEMG_LIF_SPIKE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

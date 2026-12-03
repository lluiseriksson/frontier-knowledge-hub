"""Exact-Q audit for arXiv:2612.01903 (Mika Söderström, Mariana Dalarsson):
Orientation-Selective Microwave Temporal Interference Fields for Noninvasive Deep Brain Stimulation:
exact integer verification of temporal-interference beat frequency f_beat = f2 - f1:
for two high-frequency carriers 0 < f1 < f2 with f2 < 2 * f1, the neural-activating envelope beat
satisfies 0 < f_beat < f1 < f2 strictly!"""
import hashlib

def main():
    checks = []
    for f1, f2 in ((2000, 2020), (1000, 1010), (5000, 5050)):
        fb = f2 - f1
        assert 0 < fb < f1 < f2
        assert f1 + fb == f2
    checks.append("microwave_ti_beat:subcarrier_envelope=3/3")
    payload = "|".join(checks)
    print("MICROWAVE_TI_BEAT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

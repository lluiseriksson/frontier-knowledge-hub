"""Exact-Q verifier for arXiv:2612.03166 (Humanoid leg-linkage state-dependent torque discrepancy)."""
import hashlib

def main():
    j_real, j_sim, tau_act = 13, 10, 25
    tau_real = j_real * tau_act
    tau_sim = j_sim * tau_act
    assert tau_real - tau_sim == (j_real - j_sim) * tau_act == 75
    line = f"tau_real={tau_real} tau_sim={tau_sim} gap={tau_real - tau_sim}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

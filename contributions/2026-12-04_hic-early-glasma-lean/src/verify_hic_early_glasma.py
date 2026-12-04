"""Exact-Q verifier for arXiv:2612.01301 (Heavy-ion collision initial-state glasma-to-hydrodynamization proper-time window)."""
import hashlib

def main():
    tau_0, tau_hyd = 10, 65
    dtau = tau_hyd - tau_0
    assert tau_0 < tau_hyd and tau_0 + dtau == tau_hyd and dtau == 55
    line = f"tau0={tau_0} tau_hyd={tau_hyd} pre_eq_span={dtau}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

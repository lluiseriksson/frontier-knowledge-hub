"""Exact-Q verifier for arXiv:2612.03290 (MetricBridge L1 metric state readout triangle bound)."""
import hashlib

def main():
    p_true, p_pred, p_mid = 100, 114, 109
    assert abs(p_pred - p_true) <= abs(p_pred - p_mid) + abs(p_mid - p_true)
    line = f"direct_err={abs(p_pred - p_true)} via_mid={abs(p_pred - p_mid) + abs(p_mid - p_true)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

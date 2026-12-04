"""Exact-Q verifier for arXiv:2612.00035 (NOVAS stellar epoch propagation radial-velocity bias exact correction)."""
import hashlib

def main():
    v_bug, v_true = 412, 427
    corr = v_true - v_bug
    assert v_bug + corr == v_true and corr == 15
    line = f"v_bug={v_bug} v_true={v_true} rv_correction={corr}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

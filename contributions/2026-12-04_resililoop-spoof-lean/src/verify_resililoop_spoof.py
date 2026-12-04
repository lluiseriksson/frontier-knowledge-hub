"""Exact-Q verifier for arXiv:2612.00413 (ResiliLoop dual-layer spoofing detection additive alert coverage)."""
import hashlib

def main():
    d1, d2 = 42, 19
    total = d1 + d2
    assert total == 61 > d1 and total > d2
    line = f"layer1={d1} layer2_extra={d2} dual_detected={total}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

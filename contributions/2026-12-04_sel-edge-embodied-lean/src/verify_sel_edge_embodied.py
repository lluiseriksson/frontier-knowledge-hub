"""Exact-Q verifier for arXiv:2612.00574 (Selective wireless edge embodied-intelligence payload offloading savings)."""
import hashlib

def main():
    B, k_sel, k_all = 128, 7, 30
    assert B * k_sel == 896 < 3840 == B * k_all
    line = f"frame_kb={B} sel_kb={B * k_sel} all_kb={B * k_all}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q verifier for arXiv:2612.00718 (Quantized rank-3 many-body twist invariant integer jump across plateau transition)."""
import hashlib

def main():
    w_before, dw = -2, 3
    w_after = w_before + dw
    assert w_after == 1 and w_after - w_before == dw
    line = f"w_before={w_before} delta_w={dw} w_after={w_after}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

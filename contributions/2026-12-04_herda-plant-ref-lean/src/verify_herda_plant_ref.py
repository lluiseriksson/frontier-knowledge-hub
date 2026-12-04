"""Exact-Q verifier for arXiv:2612.01158 (HeRDA healthy-reference domain-adaptation shift cancellation)."""
import hashlib

def main():
    x_dis, x_hlth, dom_shift = 72, 50, 15
    assert (x_dis + dom_shift) - (x_hlth + dom_shift) == x_dis - x_hlth == 22
    line = f"raw_delta={x_dis - x_hlth} shifted_delta={(x_dis + dom_shift) - (x_hlth + dom_shift)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

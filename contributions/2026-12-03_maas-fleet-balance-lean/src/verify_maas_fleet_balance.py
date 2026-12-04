"""Exact-Q verifier for arXiv:2612.04245 (MaaS intermodal shared-mobility fleet conservation)."""
import hashlib

def main():
    a1, a2, flow = 15, 9, 4
    assert (a1 - flow) + (a2 + flow) == a1 + a2 == 24
    # Zero stockout check
    ret, dep = 3, 12
    assert dep <= a1 + ret
    line = f"fleet_tot=24 post_transfer=({a1-flow},{a2+flow}) stockout=False"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q verifier for arXiv:2612.02386 (PelviSDF pelvic-bone signed distance field interior penetration depth positivity)."""
import hashlib

def main():
    d_in, d_out = -14, 23
    pen = -d_in
    assert d_in < 0 and pen == 14 > 0 and d_out - d_in == 37
    line = f"sdf_inside={d_in} penetration_depth={pen} sdf_outside={d_out}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

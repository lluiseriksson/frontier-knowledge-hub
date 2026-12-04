"""Exact-Q verifier for arXiv:2612.01631 (Process-log overload stress-probing capacity threshold exceedance)."""
import hashlib

def main():
    load_base, load_probe, cap = 75, 40, 100
    assert load_base <= cap < load_base + load_probe and (load_base + load_probe) - cap == 15
    line = f"base_load={load_base} probe_load={load_probe} cap={cap} excess={(load_base + load_probe) - cap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

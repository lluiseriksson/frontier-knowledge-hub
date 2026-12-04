"""Exact-Q verifier for arXiv:2612.03487 (Mechanical Conscience normative penalty reversing unsafe DCI utility)."""
import hashlib

def main():
    u_safe, u_unsafe, pen = 70, 85, 25
    assert u_unsafe > u_safe and u_unsafe - pen == 60 < u_safe
    line = f"u_safe={u_safe} u_unsafe={u_unsafe} pen={pen} net_unsafe={u_unsafe - pen}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

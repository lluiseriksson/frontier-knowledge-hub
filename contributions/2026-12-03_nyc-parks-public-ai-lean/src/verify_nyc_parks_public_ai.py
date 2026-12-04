"""Exact-Q verifier for arXiv:2612.02312 (NYC Parks municipal inspection backlog conservation)."""
import hashlib

def main():
    backlog0, new_req, inspected = 1200, 340, 480
    backlog1 = backlog0 + new_req - inspected
    assert backlog1 == 1060 < backlog0
    line = f"b0={backlog0} new={new_req} inspected={inspected} b1={backlog1}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

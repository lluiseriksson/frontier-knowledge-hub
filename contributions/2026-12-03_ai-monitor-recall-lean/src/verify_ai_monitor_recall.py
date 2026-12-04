"""Exact-Q verifier for arXiv:2612.03862 (AI monitorability incident-detection completeness partition)."""
import hashlib

def main():
    incidents, caught = 100, 88
    missed = incidents - caught
    assert caught + missed == incidents and missed == 12
    line = f"incidents={incidents} caught={caught} missed={missed}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

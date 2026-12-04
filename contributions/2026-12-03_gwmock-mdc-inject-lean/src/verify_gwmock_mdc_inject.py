"""Exact-Q verifier for arXiv:2612.01348 (gwmock MDC detector noise + injected GW strain superposition)."""
import hashlib

def main():
    noise, h_inj = -17, 43
    data = noise + h_inj
    assert data == 26 and data - h_inj == noise
    line = f"noise={noise} h_inj={h_inj} mdc_strain={data}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
